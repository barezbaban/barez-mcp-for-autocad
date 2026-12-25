"""Read-only diagnostics for Barez MCP for AutoCAD on macOS."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import sys

TOOLS = {"tabs": "list_tabs", "selection": "get_selection"}
# Only reviewed plugin trees from the published installer format can run.
TRUSTED = {
    "0.6.6": "d4e64185df7a8eeb0657f61977aa6427669d01070fbe5cb823988bb81a6117fc",
    "0.6.5": "4dc32d0583b5bb23b39dc387b0200a4f199ec912bd9d3946d8c3c949eb46f0dd",
    "0.6.4": "6cd61dc3c09da03b3dfa035fc5aea040894cfc06c46562f2a9914bac57055122",
    "0.6.3": "161c4a3b50d3c98774cd443870b6c3647a46846d705db8c5dd85d4fa5da0361f",
}


def digest(folder):
    files = {}
    for path in [folder, *folder.rglob("*")]:
        meta = path.lstat()
        if (not (stat.S_ISDIR(meta.st_mode) or stat.S_ISREG(meta.st_mode))
                or meta.st_uid != os.getuid() or meta.st_mode & 0o022):
            raise RuntimeError("Unexpected plugin file, ownership or write access.")
        if stat.S_ISREG(meta.st_mode) and path.name != ".DS_Store":
            files[str(path.relative_to(folder))] = hashlib.sha256(path.read_bytes()).hexdigest()
    return hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()


def installed():
    root = Path.home()/".codex/plugins/cache/autocad-local/autocad-mac"
    for version, expected in TRUSTED.items():
        folder = root/version
        if not os.path.lexists(folder):
            continue
        if folder.resolve() != folder or not folder.is_dir() or digest(folder) != expected:
            raise RuntimeError("The local plugin differs from this client's supported release.")
        host = folder/"CADHost"
        if not os.access(host, os.X_OK):
            raise RuntimeError("The installed helper is not executable.")
        return version, host
    raise RuntimeError("Install a compatible Barez MCP for AutoCAD release first.")


def query(command):
    version, host = installed()
    packets = [
        dict(id=1, method="initialize", params=dict(protocolVersion="2025-06-18", capabilities={},
             clientInfo=dict(name="barez-read-only", version="0.6.6"))),
        dict(method="notifications/initialized", params={}),
    ]
    if command == "status":
        packets.append(dict(id=2, method="tools/list", params={}))
    tool = "bridge_status" if command == "status" else TOOLS[command]
    packets.append(dict(id=3, method="tools/call", params=dict(name=tool, arguments={})))
    request = "".join(json.dumps(dict(jsonrpc="2.0", **p))+"\n" for p in packets)
    proc = subprocess.run([str(host)], input=request, text=True, capture_output=True,
                          cwd=host.parent, timeout=25, check=True,
                          env=dict(HOME=str(Path.home()), PATH="/usr/bin:/bin", LANG="en_US.UTF-8"))
    results = {}
    for line in proc.stdout.splitlines():
        reply = json.loads(line)
        if "error" in reply:
            raise RuntimeError(reply["error"]["message"])
        if "id" in reply:
            results[reply["id"]] = reply["result"]
    server = results[1]["serverInfo"]
    if server["name"] != "autocad-mac" or server["version"] != version:
        raise RuntimeError("Unexpected server identity.")
    result = results[3]
    text = result["content"][0]["text"]
    if result.get("isError"):
        raise RuntimeError(text)
    data = json.loads(text)
    if command == "status":
        return dict(server=server, tools=len(results[2]["tools"]), panel=data.get("panel"))
    return data


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["status", *TOOLS])
    try:
        print(json.dumps(query(parser.parse_args().command), indent=2))
    except (OSError, RuntimeError, ValueError, KeyError, IndexError, subprocess.SubprocessError) as exc:
        sys.exit(str(exc))

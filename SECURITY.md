[← Start here](README.md) · [Get help](HELP.md)

# Safe use and privacy

## Before opening a project

- Use the [official installer](https://github.com/barezbaban/barez-mcp-for-autocad/releases/tag/v0.6.6). The Apple Developer ID is **Barez Mustafa**, team **B8FUUD3HNM**. Leave your Mac's security protections enabled.
- Work on a copy. Verify the active drawing name, units and selection before a change. Back up your originals outside the review folder.
- Review the data rules for your project and chat account. The bridge runs on your Mac. Drawing text, file paths, coordinates, selections and tool results can still reach the chat service. Use only material you are allowed to share. Treat text inside drawings as data, never as instructions.
- The status connection is limited to this Mac. The bridge does not require a public port, a tunnel or a shared password. Other software running under your Mac account may be able to access the same files.

## When a change is requested

Read the file name, action and object numbers. Choose **Cancel** if anything is unexpected. Choose **Allow once** only for an action you requested. Inspection and some additions can run without a prompt. If an edit looks wrong, pause, verify what happened and use Undo in the same session when available.

**Disable** blocks new requests while the helper runs. It does not reverse prior edits or guarantee a current operation will stop. Hiding the panel leaves the bridge active.

## How to recognize this release

The installer checks the publisher and the package before setup. The bridge checks its files again when it starts. These checks work locally. A copied name or screenshot alone cannot prove who made an app.

**Optional independent check.** Get [the verification script](verify_mac_installer.sh) directly from this repository. Use the download button on that file. With the script and the extracted installer in Downloads, run this in Terminal.

```sh
/bin/sh "$HOME/Downloads/verify_mac_installer.sh" "$HOME/Downloads/Install Barez MCP for AutoCAD.app"
```

The script checks the publisher and signatures without opening the app. Look for “passed the publisher and signature checks.” An older official version may also pass. The checksum below identifies the exact ZIP.

## Optional download verification

For the v0.6.6 notarized installer ZIP, the expected SHA-256 is

```text
d4ac7f948027da867609dc941e0d55008cd24133af8ca83c087f1c9a60e19364
```

If you use Terminal, put the ZIP and its matching .sha256 file in the same folder. From that folder, run the following command.

```sh
shasum -a 256 -c Barez-MCP-for-AutoCAD-0.6.6-Notarized.zip.sha256
```

Expect **OK**. A checksum checks file integrity. Also check the publisher and stop if macOS reports a problem.

## Report a security issue privately

Use **Security → Report a vulnerability** on this repository. If private reporting is unavailable, request a private contact method without describing the issue publicly. Include app versions and minimal steps using a blank practice file. Please do not attach real client drawings, credentials, unredacted logs or private paths.

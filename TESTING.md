[← Start here](README.md) · [Troubleshooting](HELP.md)

# What works in the Mac preview

**v0.6.6** is a free preview for Apple silicon Macs. The release checks used one Mac, temporary user profiles and disposable drawings. Keep backups and start on a practice drawing.

## What happens when I ask a question?

1. You select an object in AutoCAD. Switching to chat leaves the drawing open.
2. A compatible local chat can call the bridge through MCP, the Model Context Protocol. The desktop app starts a helper on your Mac and communicates with it through standard input and output.
3. An AutoCAD add-in reads the selection or works on a specific drawing tab. An object number alone can belong to several drawings, so the tab matters. Some operations use a separate AutoCAD engine to create and reopen a copy instead.
4. The result goes back to chat. AutoCAD remains the place to inspect the drawing. A separate local WebSocket updates the connection indicator. It carries status, while drawing requests use the local bridge.

## What we checked in v0.6.6

| Area | Result |
| --- | --- |
| Installer | Apple accepted the signed build. The attached ticket, developer signatures, Gatekeeper and Mac distribution checks passed. We checked a clean installation, a repeat installation and upgrades from v0.6.4 and v0.6.5. |
| File checks | The bridge refused changed files and copies with a replacement local signature. The optional diagnostic client recognized the final build. |
| Drawing tools | The local desktop runtime found all 181 tools. AutoCAD 2027 Core Console created and reopened practice drawings. We checked layers, basic geometry, six solids, 52 drafting recipes, 13 revision tools and two array tools. |
| Panel | The panel passed separate control and connection tests. We have not repeated a full desktop restart, live tab switching, approval prompts or a chat with the model on this release. |

## Earlier desktop checks on v0.6.5

These results and the AutoCAD screenshots are from the previous release. They describe what worked on one Mac with AutoCAD 2027 and local Codex in ChatGPT for Mac.

| Area | Result |
| --- | --- |
| Installer | Apple notarization, attached ticket, signatures, Gatekeeper and macOS distribution checks passed. Clean and repeat installation were exercised in temporary profiles. The v0.6.4 upgrade, configuration retention, startup conflict handling, rollback and damaged-package tests passed. |
| Startup | Direct DWG launch and opening from a local chat both reached the intended first drawing. Direct launches in the final tests took about 42 and 53 seconds. A launch requested through the MCP took about 27 seconds. |
| Multiple tabs | Two drawings started with the same object number. Reads, selections and four step-by-step additions stayed with the intended tab. The original files on disk stayed unchanged. |
| Selection | The Studio 01 example has 98 objects. Selecting the tabletop returned one closed polyline on A-FURN. Its four corners gave a 2,030 × 1,120 mm rectangle. |
| Approval | A dedicated live Cancel test rejected a move and preserved all three objects. Two earlier prompts intended for cancellation resulted in moves. The buttons used on those attempts could not be confirmed. The original geometry was restored. A 100 mm move and Undo in the same session passed. |
| Panel | Foreground attachment, hiding, restoring and local WebSocket ownership passed live. Logs and Disable/Enable passed isolated panel tests. The full button sequence still needs confirmation inside AutoCAD on this build. |
| Drawing tools | All 181 tools were discovered. Representative checks included a 240-object gallery, six 3D solids, layer changes, text corrections, drawing comparisons, arrays and revision tools. The final packaged suite passed 57 tests. |

## Limits to keep in mind

- The 181 count is the tool list. We have not run every tool live in every combination.
- A second physical Mac, Intel, every AutoCAD language and custom startup configuration remain unverified. Other clients and Windows are outside this preview.
- Model space checks can miss details of paper space, blocks, external references and complex geometry. A preview is an approximation. Inspect the DWG before issuing it.
- A new session can lose the previous session's tracked Undo history. Keep copies. If a command times out, inspect first.
- The first launch of a freshly copied helper can be slower than repeat launches. A green light cannot guarantee a successful command.

## Optional diagnostics for technical users

The installer includes its own runtime. The separate read-only diagnostic script requires Python 3.9 or later and an installed, supported copy of the bridge. It checks the plugin file fingerprint before launching the local helper. It recognizes versions 0.6.6, 0.6.5, 0.6.4 and 0.6.3 in that order. From the public repository folder you can run one of these commands.

```sh
python3 -I cad_client.py status
python3 -I cad_client.py tabs
python3 -I cad_client.py selection
```

These commands report the server and panel, list open tabs or inspect the current selection. The output may include sensitive project data. Redact it before sharing. No commands are needed for normal installation.

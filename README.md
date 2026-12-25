![Barez MCP for AutoCAD by Barez Sardar](images/cover.svg)

# Work on your AutoCAD drawing from chat

Select a wall, a table or a note in AutoCAD. Ask ChatGPT about it in a **local Codex chat**. See what it found, try a change on a copy and check the result in AutoCAD.

[![Download Barez MCP for Mac, installer ZIP](images/download.svg)](https://github.com/barezbaban/barez-mcp-for-autocad/releases/download/v0.6.6/Barez-MCP-for-AutoCAD-0.6.6-Notarized.zip)

**Free Mac preview · v0.6.6 · 11.1 MB**<br>
[Printable guide (PDF)](https://github.com/barezbaban/barez-mcp-for-autocad/releases/download/v0.6.6/Barez-MCP-Quick-Start.pdf) · [Installation](#install-in-four-steps) · [Examples](EXAMPLES.md) · [Troubleshooting](HELP.md) · [Release notes](https://github.com/barezbaban/barez-mcp-for-autocad/releases/tag/v0.6.6)

![AutoCAD showing the Studio 01 meeting room and workspace, with a connected Barez MCP panel in the upper right](images/studio.png)

*Studio 01 is a demonstration drawing made with the bridge. The AutoCAD screenshots show v0.6.5. The installer preview below shows v0.6.6. The drawing has 98 objects, a meeting room and a small studio. The green dot in the upper right shows that the panel is connected.*

## Why I built it

I wanted to be able to point to a wall in AutoCAD and ask, “Why does this opening look off-center?” Explaining which wall I meant, measuring both sides, then checking the same detail in several rooms took longer than it should.

I liked being able to work from chat and watch the design take shape in Figma. I wanted that feeling in AutoCAD too. My goal was to keep the drawing in front of me, see what changed and decide what to keep.

— **Barez Sardar**

## Will it work on my computer?

You need all three items below.

- **A Mac with Apple silicon** (M1 or newer) running macOS 14 or later. Check the Apple menu → **About This Mac**.
- **AutoCAD 2027 for Mac**, licensed, installed in its usual location and opened at least once.
- **[ChatGPT for Mac](https://chatgpt.com/download/)** in Applications, with access to a local Codex session. If you only have a browser chat, phone or cloud workspace, this setup won't connect to your Mac.

The installer includes the runtime and checks the publisher automatically. Barez MCP needs no activation key. You can skip the Code button, Terminal, Python and developer tools. This preview targets Mac. Windows, AutoCAD LT and other chat apps are outside this guide.

## Install in four steps

**Updating from v0.6.4 or v0.6.5?** Follow the same four steps. Keep your current installation in place. If setup finds changed files and stops, [check the troubleshooting guide](HELP.md) before trying again.

1. **Save your work and quit AutoCAD.** Use **AutoCAD → Quit AutoCAD** or press **⌘Q**. Save any work in ChatGPT before restarting it.
2. **[Download the Mac installer](https://github.com/barezbaban/barez-mcp-for-autocad/releases/download/v0.6.6/Barez-MCP-for-AutoCAD-0.6.6-Notarized.zip).** Open Downloads in Finder. Double-click the ZIP if it hasn't already expanded. Open **Install Barez MCP for AutoCAD**. GitHub's two “Source code” downloads contain the public guide and optional diagnostic client.
3. **Read the setup window and choose Install.** The expected Apple Developer ID is **Barez Mustafa**. If macOS reports damage or an unverified developer, stop and [check the download](HELP.md). If your office uses a custom AutoCAD startup script, check with your CAD manager before installing.
4. **Open AutoCAD first.** Wait for the Start tab, then open a test DWG. Quit and reopen ChatGPT, start a **new local Codex chat** and keep AutoCAD open.

<details>
<summary>What does the installer look like?</summary>

![Preview of the installer with Cancel and Install buttons](images/install.png)

*Preview rendered from the v0.6.6 setup dialog. The installer adds the bridge and the panel to your Mac account. It can add a drawing startup file in an unused location. It preserves existing startup files.*

</details>

## Make sure it's connected

Bring AutoCAD to the front with a drawing open. The panel sits in the upper-right corner. It hides when you switch away from AutoCAD.

![Barez MCP status panel showing Connected to AutoCAD 2027, Logs and Disable](images/compact.png)

Paste this into your new chat.

> What version of Barez MCP is running? Tell me the active AutoCAD drawing name and units. Read the model space object count from that exact tab. Do not change anything.

Check for **v0.6.6**, the **same file name** you see in AutoCAD and a **real object count**. An empty drawing can have zero objects. If only the connection light works, visit [Help](HELP.md) before making edits.

## Try your first selection

Click once on the edge of a rectangular object in your test drawing. Leave it selected, switch to your local chat and ask this question.

> What did I select? Tell me its layer, width and height in the drawing's units. If you can't see my selection, stop. Don't change the drawing.

| What I selected | What the bridge found |
| --- | --- |
| ![The table outline selected in blue with four square corner grips](images/table.png) | In Studio 01, the blue outline is **one closed polyline** on the **A-FURN** layer. Its four corners give a width of **2,030 mm** and a depth of **1,120 mm**. The six chairs are separate objects. Your own measurements will depend on what you selected. |

**Ready to draw?** Try [a centered doorway, a layer check or a two-room layout](EXAMPLES.md). Start with a disposable drawing. Keep your original and review dimensions before using the result.

## Stay in control

| Control | What it does |
| --- | --- |
| **Logs** | Shows recent connection and progress messages. |
| **Disable** | Blocks new bridge requests. Let any current operation finish. Choose **Enable** to resume. |
| **×** or **MCPPANEL** | Hide the panel, or type `MCPPANEL` in AutoCAD and press Return to bring it back. Hiding leaves the bridge enabled. |
| **Cancel** | Reject a pending change. Read the drawing name and action before choosing **Allow once**. |

Some additions can run without a prompt. For changes to existing objects, use a separate review copy. Ask for small steps and inspect the result before saving. Chat can receive drawing details, selections and paths. Use only files you have permission to share. [Read the privacy guide](SECURITY.md).

## What's included

MCP is the connection that lets a compatible chat use tools on your Mac. This preview offers **181 tools** for inspection, layers, drafting, selection, measuring and more. AutoCAD handles the drawing. The local WebSocket carries status. [How it works and what was tested](TESTING.md).

The [MIT license](LICENSE) covers the public diagnostic client and documentation. The compiled bridge and installer have [separate terms](BINARY-TERMS.txt). You can download and use the installer free of charge. The bridge source is private.

Barez MCP is an independent project by Barez Sardar. Autodesk and OpenAI do not sponsor or endorse it. AutoCAD is a trademark of Autodesk, Inc. Other marks belong to their respective owners.

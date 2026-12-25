[← Installation](README.md) · [Practice drawings](EXAMPLES.md) · [Privacy](SECURITY.md)

# Help with Barez MCP for AutoCAD

## Which file do I open?

Choose [the Mac installer ZIP](https://github.com/barezbaban/barez-mcp-for-autocad/releases/download/v0.6.6/Barez-MCP-for-AutoCAD-0.6.6-Notarized.zip). In Finder, open Downloads. If you already see **Install Barez MCP for AutoCAD**, open it. Otherwise double-click the ZIP first. The PDF is a guide. The small file ending in .sha256 is optional verification information.

If you see a folder containing a README and a Python file, you downloaded the source archive. Use the installer link above.

## macOS won't let me open it

Stop if the publisher is unexpected, the installer looks damaged, or you're asked to weaken security. Keep Gatekeeper enabled. Download a fresh copy from the [official release page](https://github.com/barezbaban/barez-mcp-for-autocad/releases/tag/v0.6.6), extract it locally and verify the publisher. The product is by **Barez Sardar**. Its Apple Developer ID is **Barez Mustafa**.

If the bridge says its files changed, stop. Keep your DWGs, settings and custom startup files. Download the [official installer](https://github.com/barezbaban/barez-mcp-for-autocad/releases/tag/v0.6.6) again. If setup refuses to replace an existing file, leave it in place and report the message without including personal paths.

If you still see a warning, ask your Mac administrator for help. [Apple explains these warnings](https://support.apple.com/en-us/102445).

## The installer says to quit AutoCAD

Save every drawing you need, including changes in background tabs. Quit with **⌘Q**. Closing just the drawing window can leave AutoCAD running. Reopen the installer after AutoCAD closes. A restart clears your AutoCAD undo history.

If setup reports a changed file or a conflict, keep the existing files and contact your CAD manager. Avoid deleting startup files or resetting preferences.

## I don't see the panel

1. Open **AutoCAD 2027 for Mac** first. Wait for the Start tab, then open a test drawing. Starting up can take around a minute on the test Mac.
2. Click the AutoCAD window and close any open dialogs when safe. The panel hides when another app is in front.
3. Type **MCPPANEL** in AutoCAD's command line and press Return. This toggles the panel. If it appears, stop there.
4. If AutoCAD reports an unknown command, save all work, quit normally, and launch AutoCAD first again. Confirm setup completed for the same Mac account. Ask your CAD manager to check custom startup files if the problem continues.

![Expected status while AutoCAD is in front](images/compact.png)

## The panel is green but chat can't see the drawing

The light reports a connection. You can check an actual drawing with this request.

> Confirm the bridge version. List the open drawing names. Read the units and model space object count on the active tab only. Stop if the tab changes.

Use **local Codex** in ChatGPT for Mac. If this chat reports an old version, save your work, quit ChatGPT completely, reopen it and start a new session. This release should report **0.6.6**. If local Codex is unavailable, check your app and workspace access.

## Commands are disabled or busy

Check **Logs**. If the button says **Enable**, choose it when ready. Otherwise, wait for the current command to finish. Complete or cancel any pending AutoCAD action yourself. Send one inspection request before trying another change.

## It read the wrong drawing or missed my selection

Stop editing. Select the intended drawing tab in AutoCAD, click the outline of the object once and leave the selection visible. A hover or highlighted grip may not be enough. Ask for the file name, layer and number of selected objects. If these do not match, stop.

## It timed out. Should I ask again?

**Inspect first.** The edit might already have happened. A second request could duplicate the work. Ask chat to read the existing geometry and identify which steps succeeded before continuing.

## Where did my changes go?

Ask for the full path of the review drawing. A review copy is a separate DWG. An asterisk on an open tab usually means there are unsaved changes. If you want to keep a version, check the tab and use **Save As** with a new name in your project folder. Keep the original until you verify the copy.

## How do I switch it off?

Choose **Disable** on the panel to block new requests. Hiding the panel just hides it. If you need to remove the installation, contact your CAD manager or [ask for help](https://github.com/barezbaban/barez-mcp-for-autocad/issues/new). This preview has no one-click uninstaller. Do not remove shared AutoCAD support folders.

## Still stuck?

[Report an issue](https://github.com/barezbaban/barez-mcp-for-autocad/issues/new) with your Mac chip, macOS version, AutoCAD version, bridge version, what you tried and what happened. Use a blank test drawing. Remove names, paths and client details from screenshots. For a security issue, [report privately](SECURITY.md).

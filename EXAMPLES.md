[← Start here](README.md) · [Get help](HELP.md)

# What can I ask AutoCAD to do?

Use one example at a time in a local Codex chat. The easiest way to get a useful result is to name the drawing, give units and say what should stay unchanged.

## 1. Understand a drawing someone sent you

Open a DWG you have permission to use. Start with a read-only question.

> Check the active drawing without changing it. Tell me the file name, units, five busiest layers and what types of objects they contain. Flag anything you're unsure about.

If units are missing, confirm them with the person who created the drawing. A line 900 units long is only 900 mm when the drawing uses millimetres.

## 2. Find out why a doorway looks wrong

Select the door opening's two wall returns and the door leaf. A return is the length of wall left on either side of the opening.

> Read my selection first. Measure the clear gap and the two wall returns. Tell me how far the opening is from the center. If you can't identify both ends of the wall, ask me to select them. Leave the drawing alone.

For a **3,400 mm** wall with a **900 mm** opening, equal returns should each be **1,250 mm**. If one is 1,100 mm and the other is 1,400 mm, the opening needs to shift 150 mm toward the longer side. Confirm which side that is in your view.

> On a new review copy only, center that opening. Keep it 900 mm wide and preserve both outside wall ends. Read back both returns. Stop before saving over anything.

## 3. Create a practice drawing

This gives you a file you can experiment with without using a client project.

> Create a new blank metric review drawing. Use millimetres. Create a Walls layer and a Doors layer. Draw one horizontal wall 3,400 mm long and 200 mm thick. Cut a centered 900 mm opening and draw one inward swinging door. Open the copy in AutoCAD. Tell me the two return lengths.

Look for two equal 1,250 mm lengths and a clear gap. Check that the arc swings to the intended side. A line drawn across the opening would be a reason to stop and inspect it.

## 4. Try the Studio 01 layout

![Studio 01 with a meeting room on the left and a smaller workspace on the right](images/studio.png)

This is a starting brief for a similar plan. The pictured demonstration used several drafting operations. A chat can choose different details.

> Create a new 9,400 × 5,000 mm rectangular studio using outside dimensions. Use 200 mm walls. Place the center of a dividing wall 6,000 mm from the left outside face. Put the meeting room on the left and the workspace on the right. Add a 900 mm entrance centered along the meeting room's front wall, and a 900 mm connecting door near the front. Add one three-pane window per room on the opposite wall. Check each opening and show me the plan before adding furniture.

> In that same review copy, add a table with six chairs on the left and a desk on the right. Keep furniture clear of both door swings. Use separate layers for walls, glass, doors, furniture and notes. Label each room once. Show the changes in small steps and check the final clearances.

![Panel example showing the second of five steps](images/progress.png)

*The progress panel can show which step is running. A separate review drawing may appear all at once when AutoCAD opens it.*

## 5. Tidy up a sheet

> In the active drawing, inspect model space for overlapping labels, duplicate notes and walls that appear slightly misaligned. List the clearest examples and give me a way to find each one. Don't move anything.

> Work on a separate review copy. Move only the labels we agreed on, one group at a time. Keep text size, wording and layers unchanged. Show me the before and after positions.

## 6. Check a revision before you keep it

> Check the drawing name, then compare this review copy with the saved source. List added, removed and moved objects separately. Tell me what you couldn't compare. Do not save.

If two open drawings have objects with the same number, the file and tab matter. Verify the target first. If something looks wrong, stop and ask for an inspection. For the last tracked change, request Undo before ending the edit session.

**Before building or issuing drawings**, verify dimensions, units, safety clearances and applicable requirements with a qualified professional. These examples are drafting exercises.

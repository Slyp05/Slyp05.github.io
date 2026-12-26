# Store text

Title: `Scry - The Inspector That Understands Your Code`

## Summary

An Inspector that reads your C# code: every field, property and method, live, with the right control, buttons you can undo, and no attributes or custom editors to write.

## Tags

Entered one per tag, in this order:

1. Inspector
2. editor extension
3. custom Inspector
4. button
5. attributes
6. custom editor
7. property drawer
8. undo
9. debug
10. static analysis
11. workflow
12. productivity
13. AI
14. serializable dictionary
15. Play mode

Swaps: non-serialized, Inspector button, method button, async, coroutine, Roslyn.

## Description

Plain text, pasted as is into the Asset Store description field (it renders no code blocks or markdown).

---

Scry replaces Unity's Inspector with one that reads your C# code, down to the body of every method.

• It shows everything your scripts contain, not only serialized fields, and keeps it live.
• It picks the right control for each value from what your code does with it, so you no longer need attributes such as [Range] or [Min], or a custom editor.
• It turns your methods into buttons you can safely click.
• It points out mistakes before you play or build.
• It lets you use scripts you didn't write, from a teammate, an asset or an AI, without reading their code first.

And it still looks and works like Unity's Inspector, so there is little to learn.

📜 Everything in Your Script, Live

Unity's Inspector shows only serialized fields. Scry also shows your non-serialized fields, your properties, your methods, and your events with the methods listening to them, in the order you wrote them. Your static members show on request.

All of it stays live, in Edit mode and in Play mode: values and getters update as your game runs, and warnings follow them. Change any value, private ones included, in the middle of Play mode and see what happens, without adding [SerializeField] or a debug menu.

Every value is editable, including types Unity's Inspector can't draw:
• Dictionaries, sets, queues, stacks and your own collections edit like lists. Select several elements to duplicate or delete them together.
• Arrays of two dimensions or more edit as grids, with rows and columns you can insert, resize and name with an enum.
• A field holding a plain C# class expands as a foldout.
• An interface or base class field gets a searchable type picker: pick a type, and Scry creates the object.
• A dictionary or grid you serialize through your own fields shows as one value, marked serialized, with prefab overrides.

The search box in each component's header finds any member, including members of nested objects.

🔮 No Attributes, No Custom Editors

Scry picks each control from what your code does with the value:
• min and max limits on numbers your code clamps or wraps
• dropdowns for values your code compares against a fixed set
• units on numbers: seconds, meters, m/s, km/h, rpm, kg, kN
• layer, layer mask and scene dropdowns on values your code uses as one
• read-only for fields OnValidate always overwrites
• enum names as labels on arrays indexed by an enum
• strikethrough on fields that have no effect in the current state

Headers, tooltips and separators come from your /// comments, and each #region becomes a foldout.

🛡️ Methods as Buttons

Every method gets a button, so you can call it from the Inspector without a [ContextMenu] or a test script. Scry knows what each method changes before you click:
• A method that changes nothing shows its result live, right in its row, like a property.
• A method that changes only its own object is recorded as a single undo step.
• A method that does something Scry can't undo, such as writing a file, asks first and shows the line that does it.

Hover a method to highlight the fields it reads and writes, and preview the values it would set. With several objects selected, one click runs it on each, as one undo step.

Coroutines and async methods run from their button too. Click again to stop one.

⚠️ Mistakes Shown in the Inspector

Scry flags values your code will fail on:
• a tag that doesn't exist in the project, or a state that isn't in the Animator
• a divisor set to 0
• a component your code needs that the GameObject doesn't have
• a reference that doesn't implement the interface your code casts it to
• a dictionary missing a key your code reads
• curve keys outside the range your code evaluates
• a format string with too few arguments, or text your code parses that won't parse

It also flags code that compiles in the Editor but breaks a player build, such as a call to an Editor-only API outside #if UNITY_EDITOR. And it warns about a static field that keeps its value across Play sessions when Domain Reload is disabled.

Each problem shows on its member, with the line of code that causes it and a one-click fix when Scry has one.

✨ Built-In Quality of Life

• Hover a sprite, a prefab or an AudioClip to see it larger.
• Create a ScriptableObject right from its empty field.
• Read a list or an object on one line, without opening it.
• Reset a field to the value your code gives it.
• Pick a layer by name, on int fields too.
• Open a referenced object in its own window.

🎛️ Adjust It Visually

Change how Scry handles any member or component from the Inspector itself:
• hide a member, or make it read-only
• group members by kind (serialized fields, properties, methods, statics), and choose which kinds show
• switch a serialized field, or a whole type, back to Unity's default drawing

Your choices change only your own Inspector. To set one for the whole team, copy it as an attribute and paste it into the script.
Project Settings disable any inference or check project-wide, and are committed to your VCS.

🤝 Works With Your Project

Scry uses Unity's own controls and colors, with a few small icons added, and replaces only the default Inspector.
• Types with their own editor, yours ([CustomEditor]), Odin's or another package's, keep it, and so do Unity's own components, such as Transform.
• Property drawers keep working, and so do prefab overrides and undo.
• Multi-object editing covers properties and methods too. Objects of different types can be edited together when they share a base class or an interface.
• For a plugin shipped as a DLL, describe its methods in a small text file and Scry uses them like your own code.
• Your scripts need no base class, and attributes are optional.
• The code analysis runs in a separate process in the background, so it never blocks the Editor.
• Scry runs only in the Editor: none of it runs in your builds.

📦 Included

• Offline documentation: User Manual and Public API.
• Source code, except the code analysis, which ships compiled.

🔧 Requirements

• Unity 6.0+

Asset uses Roslyn under MIT License; see Third-Party Notices.txt file in package for details.

💬 Support

If you have any questions or feedback, use this [contact form](https://justetools.net/contact/), or [email me](mailto:justetools@gmail.com).

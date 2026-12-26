---
layout: page
title: Scry
permalink: /scry/
image: /assets/images/scry-social.jpg
description: "An Inspector that reads your C# code: every field, property and method, live, with the right control, buttons you can undo, and no attributes or custom editors to write."
software:
  name: "Scry - The Inspector That Understands Your Code"
  store_url: https://assetstore.unity.com/packages/slug/424744
---

{% include media-gallery.html %}

**An Inspector that reads your C# code: every field, property and method, live, with the right control, buttons you can undo, and no attributes or custom editors to write.**

## Description

Scry replaces Unity's Inspector with one that reads your C# code, down to the body of every method.

- It shows everything your scripts contain, not only serialized fields, and keeps it live.
- It picks the right control for each value from what your code does with it, so you no longer need attributes such as `[Range]` or `[Min]`, or a custom editor.
- It turns your methods into buttons you can safely click.
- It points out mistakes before you play or build.
- It lets you use scripts you didn't write, from a teammate, an asset or an AI, without reading their code first.

And it still looks and works like Unity's Inspector, so there is little to learn.

## Everything in Your Script, Live

Unity's Inspector shows only serialized fields. Scry also shows your non-serialized fields, your properties, your methods, and your events with the methods listening to them, in the order you wrote them. Your static members show on request.

All of it stays live, in Edit mode and in Play mode: values and getters update as your game runs, and warnings follow them. Change any value, private ones included, in the middle of Play mode and see what happens, without adding `[SerializeField]` or a debug menu.

Every value is editable, including types Unity's Inspector can't draw:

- Dictionaries, sets, queues, stacks and your own collections edit like lists. Select several elements to duplicate or delete them together.
- Arrays of two dimensions or more edit as grids, with rows and columns you can insert, resize and name with an enum.
- A field holding a plain C# class expands as a foldout.
- An interface or base class field gets a searchable type picker: pick a type, and Scry creates the object.
- A dictionary or grid you serialize through your own fields shows as one value, marked serialized, with prefab overrides.

The search box in each component's header finds any member, including members of nested objects.

## No Attributes, No Custom Editors

Scry picks each control from what your code does with the value:

- min and max limits on numbers your code clamps or wraps
- dropdowns for values your code compares against a fixed set
- units on numbers: seconds, meters, m/s, km/h, rpm, kg, kN
- layer, layer mask and scene dropdowns on values your code uses as one
- read-only for fields `OnValidate` always overwrites
- enum names as labels on arrays indexed by an enum
- strikethrough on fields that have no effect in the current state

Headers, tooltips and separators come from your `///` comments, and each `#region` becomes a foldout.

## Methods as Buttons

Every method gets a button, so you can call it from the Inspector without a `[ContextMenu]` or a test script. Scry knows what each method changes before you click:

- A method that changes nothing shows its result live, right in its row, like a property.
- A method that changes only its own object is recorded as a single undo step.
- A method that does something Scry can't undo, such as writing a file, asks first and shows the line that does it.

Hover a method to highlight the fields it reads and writes, and preview the values it would set. With several objects selected, one click runs it on each, as one undo step.

Coroutines and async methods run from their button too. Click again to stop one.

## Mistakes Shown in the Inspector

Scry flags values your code will fail on:

- a tag that doesn't exist in the project, or a state that isn't in the Animator
- a divisor set to 0
- a component your code needs that the GameObject doesn't have
- a reference that doesn't implement the interface your code casts it to
- a dictionary missing a key your code reads
- curve keys outside the range your code evaluates
- a format string with too few arguments, or text your code parses that won't parse

It also flags code that compiles in the Editor but breaks a player build, such as a call to an Editor-only API outside `#if UNITY_EDITOR`. And it warns about a static field that keeps its value across Play sessions when Domain Reload is disabled.

Each problem shows on its member, with the line of code that causes it and a one-click fix when Scry has one.

## Built-In Quality of Life

- Hover a sprite, a prefab or an AudioClip to see it larger.
- Create a ScriptableObject right from its empty field.
- Read a list or an object on one line, without opening it.
- Reset a field to the value your code gives it.
- Pick a layer by name, on int fields too.
- Open a referenced object in its own window.

## Adjust It Visually

Change how Scry handles any member or component from the Inspector itself:

- hide a member, or make it read-only
- group members by kind (serialized fields, properties, methods, statics), and choose which kinds show
- switch a serialized field, or a whole type, back to Unity's default drawing

Your choices change only your own Inspector. To set one for the whole team, copy it as an attribute and paste it into the script.

Project Settings disable any inference or check project-wide, and are committed to your VCS.

## Works With Your Project

Scry uses Unity's own controls and colors, with a few small icons added, and replaces only the default Inspector.

- Types with their own editor, yours (`[CustomEditor]`), Odin's or another package's, keep it, and so do Unity's own components, such as Transform.
- Property drawers keep working, and so do prefab overrides and undo.
- Multi-object editing covers properties and methods too. Objects of different types can be edited together when they share a base class or an interface.
- For a plugin shipped as a DLL, describe its methods in a small text file and Scry uses them like your own code.
- Your scripts need no base class, and attributes are optional.
- The code analysis runs in a separate process in the background, so it never blocks the Editor.
- Scry runs only in the Editor: none of it runs in your builds.

## Included

- **Offline documentation:** User Manual and Public API.
- Source code, except the code analysis, which ships compiled.

## Requirements

- Unity 6.0+

Asset uses Roslyn under MIT License; see Third-Party Notices.txt file in package for details.

## Learn More

<a href="/scry/user-manual/" class="asset-store-btn">User Manual</a>
<a href="/scry/public-api/" class="asset-store-btn">Public API</a>

## Get It

{% include store-button.html %}

## Support

<a href="/contact/?package=scry&amp;category=bug" class="asset-store-btn">Report a bug</a>
<a href="/contact/?package=scry&amp;category=question" class="asset-store-btn">Ask a question</a>

## Patch Notes

<details class="patch-note" open>
<summary><strong>v1.2.0</strong> <span class="patch-date">December 26, 2026</span></summary>
<div class="patch-note-body" markdown="1">

Grids of any size, a searchable type picker, and editing objects of different types together.

Delete the Assets/Scry folder before importing. Your settings and answers are kept, and your code needs no changes.

New Features:

- Type picker: change the type a value holds from a searchable menu.
- Edit objects of different types together.
- Grids of any size and any values, with scrolling and resizable columns.
- Arrays of three dimensions or more show as grids.
- Add, insert, duplicate and delete grid rows and columns.
- Edit every collection C# lets you edit: LinkedList, SortedSet, ObservableCollection, your own and more.
- Select, duplicate and delete several elements at once.
- Indexers show in the Inspector.
- More units: km/h, rpm, kN, minutes, milliseconds and more.
- Unity 6.7 support, and Scry's dictionary for the ones Unity 6.6 saves.

Changes:

- Cleaner recaps, with brackets for each kind of value and an option to hide them.
- Click anywhere on a folding line to open it.
- Typed values apply on Enter or when you leave the field.
- The trash button sits beside the name, and empty values are created from there too.
- Inherited members show in a section per base class.
- Answers on inherited members hold on every component that inherits them.
- Sets, dictionaries, queues and stacks resize from their size field.
- Queues and stacks reorder by dragging.
- Undo covers the arguments you type for methods and events.
- "Run, Don't Ask Again" is now "Always Run".

Bug Fixes:

- Open and selected elements stay so when you reorder, add, remove or undo.
- Large dictionaries no longer slow the Editor while open, or freeze it when you add an entry.
- Methods that set an auto-property run with Undo instead of asking first.
- Methods that change other GameObjects or assets held in a list ask first: Undo did not restore them.
- Methods that change your objects through a LINQ result, a copied list or a pattern run with Undo. Scry took them for methods that change nothing.
- [field: SerializeField] properties show their unit, checks, summary and place in the script.
- Dictionary entries with a taken key are no longer lost.
- Nullable vectors and structs can be edited.
- Read-Only members can no longer be edited through their fold.
- Fixed components showing blank with some method parameters or ref properties.
- Fixed Editor windows freezing after some selection changes.
- Fixed stray Scry icons when you select objects with different components.
- Hovering a method no longer changes values Unity does not serialize.
- Fixed wrong units on values your code multiplies or divides.
- Fixed wrong limits on angles your code clamps or repeats.
- Fields no longer show ranges or warnings from another script.
- Fields your code reads are no longer marked unused, or overwritten when something reads them first.
- References and lists your game fills at runtime no longer show as missing in edit mode.
- The code analysis no longer runs out of memory on very large projects.
- Fixed lists losing a value when reordered on Unity 6.1.
- Fixed lists disappearing after removing an element on Unity 6.1 and 6.2.
- Fixed long dropdowns on Unity 6.3 and later.
- Fixed the double component header on Unity 6.6.
- Many smaller fixes to previews, Undo, Scry panels and layout.

</div>
</details>

<details class="patch-note">
<summary><strong>v1.1.0</strong> <span class="patch-date">December 5, 2026</span></summary>
<div class="patch-note-body" markdown="1">

No breaking changes!

Scry now understands physical units, the Unity calls gameplay code makes most, curve ranges, dictionary keys and platform-only code.

Multi-object editing now covers every selected object, not only the first.

New Features:

- Distances, speeds, masses and forces show their unit (m, m/s, kg, N), also through a vector's length and a division such as "elapsed / duration".
- Many more Unity and .NET calls are read: Animator states, GameObject layers, layer masks and scene build indexes get their dropdowns, and physics queries, SmoothDamp, Random.Range, Input.GetKey, mixer parameters, LINQ and more give your values their control, check and unit.
- A curve your code evaluates over a known range shows that range, and warns about keys it never reads.
- A dictionary offers the keys your code names, and shows an error with a one-click fix when a key your code needs is missing.
- Code that runs only on some platforms is marked with the platform.
- A string your code parses or formats is checked: a number for int.Parse, an enum's names for Enum.Parse, enough arguments for string.Format.
- C# patterns ("mode is A or B", "level is < 1 or > 99"), negated bounds, casts to an enum and GetComponentInChildren, GetComponentInParent and transform.Find without a check are read.
- Links in a doc comment's remarks are links in the Scry panel's text.
- A component your code needs is listed in the component's Scry panel even when it is there.

Changes:

- Every slider, dropdown, mask and unit Scry adds names the line of your code it comes from in its Scry panel, not only some of them.
- Project Settings switches that covered several inferences are split, so each inference has its own. Turning off the new Proven Effects switch makes every method, getter and setter ask before it runs.
- A value your code takes a remainder by ("total % count") is checked for 0, as one it divides by is. Dividing a decimal by 0 is an error, as with an integer.
- A grid draws any two-dimensional array of one-line values, including Unity objects, vectors and colors, and scrolls sideways with Shift and the mouse wheel.
- OnBeforeSerialize, OnAfterDeserialize and the EventSystem handlers start hidden. Unhide one from the component's Scry panel.
- A large list or dictionary no longer makes the Inspector stutter: its elements are checked a few hundred at a time, over several refreshes.

Bug Fixes:

- With several objects selected, problems, lists, method runs and their results, previews, getters, events, coroutines and one-click fixes account for every object instead of the first, and name the objects a problem or failure is on.
- A value checked with a throw no longer makes the fields read after it look conditional, and a null check that throws shows an error while the field is None.
- A value your code divides by is no longer flagged when the code already checks it for 0.
- A foreach over an array gives its elements their slider, dropdown or check, as one over a list does.
- Doc comment links to nested types, links with their own text and seealso links work, and each link is listed once.
- Saved and prefab override bars show on every part of a saved value, never on a field Unity cannot save, and an override bar is never hidden under a grey one.
- Undo and previews restore static readonly fields and ReadOnlyDictionary fields.
- A method or setter on a value folded open in the Inspector asks before it changes another object.
- ExposedReference and LazyLoadReference fields show Unity's own field.
- A method implementing an interface explicitly shows its own name.
- The Preferences page scrolls when the window is too short for it.
- On Unity 6.1 to 6.3.11, a list long enough to scroll no longer logs "Assertion failed" when something folds open inside it.
- Changing a setting while the Inspector still shows a destroyed object no longer throws.
- Layout fixes: the header Scry button and its count, a narrow list's summary, dictionary cells, and the search's hatching.

</div>
</details>

<details class="patch-note">
<summary><strong>v1.0.0</strong> <span class="patch-date">November 30, 2026</span></summary>
<div class="patch-note-body" markdown="1">

Initial release.

</div>
</details>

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
- It points out mistakes before they cost you a Play session or a build.
- It lets you use scripts you didn't write, from a teammate, an asset or an AI, without reading their code first.

And it still looks and works like Unity's Inspector, so there is little to learn.

## Everything in Your Script, Live

Unity's Inspector shows only serialized fields. Scry also shows your non-serialized fields, your properties, your methods, and your events with the methods listening to them, in the order you wrote them. Your static members show on request.

All of it stays live, in Edit mode and in Play mode: values and getters update as your game runs, and warnings follow them. Change any value, private ones included, in the middle of Play mode and see what happens, without adding `[SerializeField]` or a debug menu.

Every value is editable, including types Unity's Inspector can't draw:

- Dictionaries, HashSets, queues and stacks edit like lists.
- A field holding a plain C# class or an interface expands as a foldout. When it's null, pick a concrete type and create the instance right there.
- An empty ScriptableObject field gets a Create button.
- 2D arrays edit as a grid.
- A dictionary or grid you serialize through your own fields shows as one value, marked serialized, with prefab overrides.
- Hover an asset for a larger preview: a sprite, a prefab, an AudioClip's waveform.

The search box in each component's header finds any member, including members of nested objects.

## No Attributes, No Custom Editors

Scry picks each control from what your code does with the value:

- min and max limits on numbers your code clamps or wraps
- dropdowns for values your code compares against a fixed set
- units on numbers: seconds, meters, m/s, kg, newtons
- layer, layer mask, scene and Animator state dropdowns on values your code uses as one
- read-only for fields `OnValidate` always overwrites
- enum names as labels on arrays indexed by an enum
- strikethrough on fields that have no effect in the current state

Headers, tooltips and separators come from your `///` comments, and each `#region` becomes a foldout.

Where Unity and other packages ask you to add `[Range]`, `[ShowInInspector]`, `[Button]` or a dropdown attribute, or to write a custom editor, Scry reads the same facts from the code you already wrote.

## Methods as Buttons

Every method gets a button, so you can call it from the Inspector without a `[ContextMenu]` or a test script. Scry knows what each method changes before you click:

- A method that changes nothing shows its result live, right in its row, like a property.
- A method that changes only its own object is recorded as a single undo step.
- A method that does something Scry can't undo, such as writing a file, asks first and shows the line that does it.

Hover a method to highlight the fields it reads and writes, and preview the values it would set. With several objects selected, one click runs it on each, as one undo step.

Coroutines and async methods run from their button too, and an async method's result fills in when it finishes. Click again to stop one. An async method that takes a `CancellationToken` gets one from Scry, cancelled by that second click or by the MonoBehaviour's `destroyCancellationToken`.

## Mistakes Shown in the Inspector

Scry flags values your code will fail on:

- a tag that doesn't exist in the project
- a divisor set to 0
- a component your code needs that the GameObject doesn't have
- a reference that doesn't implement the interface your code casts it to
- a dictionary missing a key your code reads
- curve keys outside the range your code evaluates
- a format string with too few arguments, or text your code parses that won't parse

It also flags code that compiles in the Editor but breaks a player build, such as a call to an Editor-only API outside `#if UNITY_EDITOR`. And it warns about a static field that keeps its value across Play sessions when Domain Reload is disabled.

Each problem shows on its member, with the line of code that causes it and a one-click fix when Scry has one.

## Code You Didn't Write

Use a script from a teammate, an asset or an AI assistant without reading its code first.

Scry shows which values it accepts, flags the ones it would fail on, and tells you what each method changes before you click.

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
- Property drawers keep working, and so do prefab overrides, multi-object editing and undo.
- Your scripts need no base class, and attributes are optional.
- The code analysis runs in a separate process in the background, so it never blocks the Editor.
- Scry runs only in the Editor: none of it runs in your builds.

## Included

- **Offline documentation:** User Manual and Public API.
- Source code, except the code analysis, which ships compiled.

## Requirements

- Unity 6.0 to 6.6.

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

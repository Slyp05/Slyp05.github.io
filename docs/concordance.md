---
layout: page
title: Concordance
permalink: /concordance/
image: /assets/images/concordance-social.jpg
description: "Coordinate every script that writes the same value: changes combine instead of overwriting, any field or property becomes a change event, and every write is tracked."
software:
  name: "Concordance - Coordinate Scripts Sharing Values"
  store_url: https://assetstore.unity.com/packages/slug/421870
---

{% include media-gallery.html %}

**Coordinate every script that writes the same value: changes combine instead of overwriting, any field or property becomes a change event, and every write is tracked.**

## Description

Concordance lets several scripts change the same field or property without breaking each other, your own and Unity's alike, and shows you every script that writes it.

It's metaprogramming: Concordance rewrites your scripts after Unity compiles them, so a line you mark becomes a change that combines with the others. Your source files stay as you wrote them, and a line it can't rewrite is reported in your code editor as you type, with how to fix it.

## The Bug Every Project Has

Each script is correct on its own, and breaks when another one writes the same value:

- Slow motion ends and restores the time scale it cached, unpausing the game under the pause menu.
- A stun ends and re-enables movement in the middle of a cutscene.
- An effect's object is destroyed halfway, and the value it changed stays stuck forever.

These bugs only show up when two systems overlap, and the line at fault is in a different script from the one that looks broken.

## Who Changed It?

The Concordance window lists every write to a value, found in your code, with a link to each line.

During Play, it flags two scripts overwriting each other as it happens, with the line of each. It also shows the value, what it was before any change, and every active change in order, with a history of who changed it, when and from which line.

## What Should the Value Be?

Each script layers its change on the value instead of overwriting it, by marking the assignment it already has: the line stays the same, plus one "keyword".

Changes apply in an order you set per value, like Script Execution Order, and each one ends with the object that made it.

## When Did It Change?

Run code each time a field or property changes, including values Unity raises no event for, such as the time scale.

Handlers end with the object that registered them, so a forgotten unsubscribe never keeps a destroyed object alive.

## Adopt It One Line at a Time

Concordance needs no new value types and no rewrite. Code that doesn't know about it keeps working: a regular assignment still sets the value, and every change applies on top of it.

Convert the one line that causes trouble today, and the rest of your project stays as it is.

## Ready for AI-Assisted Coding

Concordance needs no AI and works the same without it. If an AI assistant writes some of your scripts, the included skills teach it how Concordance works, so it never has to guess:

- It writes each temporary change in the script that causes it, so a script written without seeing the rest of your project still combines with it.
- It reads only what the change needs, not every script that uses the value, so it spends fewer tokens.
- Before a permanent change, it reads the value as it was before any temporary one, so a temporary change never becomes permanent.
- It reads Concordance's compile-time messages, each saying how to fix it, and the active changes in Play mode.
- It offers to convert code that saves and restores a value, and converts it only when you agree.

One message to your assistant sets it up, and every later session in the project loads the skills on its own.

Tested like the code: every skill runs through real scenarios with an agent that knows nothing about Concordance, on a small fast model, and passes only when the code it writes works.

## It Follows What Unity Writes

Animation, physics and UI change values on their own every frame, and Concordance layers on top of them.

Changes apply on top of what an Animator, a Timeline or a UI control writes, frame after frame. Values the physics engine builds on, such as velocities, are refused at compile time, with what to change instead.

Exiting Play mode removes every change and puts each value back as it was, so your ScriptableObject assets keep their values.

## Where It Helps

Any value more than one system wants a say in, such as:

- **Time scale:** pause, slow motion, hit stops, bullet time.
- **Movement:** speed boosts, slows, caps and locks.
- **Physics:** gravity zones, drag, mass changes.
- **Camera:** field of view for zoom, sprint and aim.
- **Audio:** volume ducking for dialogue, menus and cutscenes.
- **UI:** buttons disabled by several conditions at once.

## More Features

- **Inspector functions:** choose what a change does in the Inspector, such as multiply, clamp or blend, and tune it in Play mode.
- **Mute:** leave one change out in the Editor to see the value without it.
- **Watch any value:** follow its writes and history, for this session or always.
- **Inspector section:** see at a glance which fields and properties of an object have changes, and which need a look.
- **Problems listed for you:** every value whose order is left undecided, or with a write that can be fixed, each saying how to fix it.
- **Setter methods too:** `SetActive` works like any property, and your own getter and setter pairs can join it.
- **Regular syntax:** write a change as a method call instead, with options such as the object it ends with.
- **Advanced API:** stop, list or release the changes of any object, such as a pooled one.
- **Test Runner support:** changes work in Edit mode tests, and are cleaned up after each test.

## Under the Hood

- **Compiled in:** no reflection, and no link.xml under IL2CPP.
- **Deterministic:** the same changes always give the same value, whichever script ran first, with the order set in code or in the Concordance window.
- **Pay for what you use:** in a build, a value nothing changes or listens to costs nothing extra, on write or per frame, and updating a change allocates nothing.
- **Any field or property:** static or instance, in generic classes too.
- **Packages and DLLs:** their writes keep working, and your changes apply on top of them.
- **Code analysis:** mistakes reported in your IDE as you type, each saying how to fix it.
- **Universal:** Every Unity 6 build target, Mono and IL2CPP, with Enter Play Mode without Domain Reload.
- **Tested:** on every Unity version from 6.0 to 6.7, with over 650 automated tests.

## Included

- **Full documentation:** Quick Usage Guide, User Manual and API reference.
- **A playable demo:** the same level of overlapping gravity zones, written once with regular assignments and once with Concordance.
- **AI skills:** for Unity AI Assistant and other coding agents.
- Source code.

## Requirements

- Unity 6.0 or newer.
- Unity's Mono Cecil package, added with the import.

Asset uses Mono.Cecil under MIT License; see Third-Party Notices.txt file in package for details.

## Learn More

<a href="/concordance/quick-usage-guide/" class="asset-store-btn">Quick Usage Guide</a>
<a href="/concordance/user-manual/" class="asset-store-btn">User Manual</a>
<a href="/concordance/public-api/" class="asset-store-btn">Public API</a>

## Get It

{% include store-button.html %}
<a href="https://justetools.itch.io/concordance" class="asset-store-btn new-tab" target="_blank" rel="noopener">Play Demo<span class="visually-hidden"> (opens in a new tab)</span></a>

## Support

<a href="/contact/?package=concordance&amp;category=bug" class="asset-store-btn">Report a bug</a>
<a href="/contact/?package=concordance&amp;category=question" class="asset-store-btn">Ask a question</a>

## Patch Notes

<details class="patch-note" open>
<summary><strong>v1.1.1</strong> <span class="patch-date">December 27, 2026</span></summary>
<div class="patch-note-body" markdown="1">

No breaking changes!

Verified on Unity 6.7.

Changes:
- Members that Unity 6.7 makes animatable (text direction and advanced text in TextMesh Pro, the exposure value of a Reflection Probe) combine with your modifiers while an animation writes them, as every other animated member does.

Bug Fixes:
- Concordance's own files no longer show static field warnings (UAL0010 and UAL0013) in the Console on Unity 6.7.

</div>
</details>

<details class="patch-note">
<summary><strong>v1.1.0</strong> <span class="patch-date">December 3, 2026</span></summary>
<div class="patch-note-body" markdown="1">

No breaking changes!

Added AI skills, which teach your AI assistant to write Concordance code. They were made with care: if you have any issue with them, please report it as a bug.

New Features:
- Added AI skills for Unity AI Assistant and other coding agents: write modifiers and observers, convert code that caches and restores values, and find out why a value is wrong. To set them up, see Use Concordance with an AI assistant in the User Manual.
- Concordance's work shows in the Profiler under its own names: `Concordance.Combine`, `Concordance.NotifyObservers` and `Concordance.BaseWrite` in CPU Usage, and a Live Members counter.
- A script renamed or moved with Unity's `[MovedFrom]` attribute keeps its modifier orders, pins, watched members and Intended writers.

Bug Fixes:
- Subscribing to or unsubscribing from an `event` declared like a field no longer throws `InvalidProgramException`. Neither does passing a field by `ref` to a generic method, such as `Interlocked.CompareExchange<T>`.

</div>
</details>

<details class="patch-note">
<summary><strong>v1.0.0</strong> <span class="patch-date">November 30, 2026</span></summary>
<div class="patch-note-body" markdown="1">

Initial release.

</div>
</details>

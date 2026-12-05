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

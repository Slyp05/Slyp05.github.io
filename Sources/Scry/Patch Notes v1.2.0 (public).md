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

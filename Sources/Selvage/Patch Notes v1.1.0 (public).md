No breaking changes!
Added AI skills. They were made with care: if you have any issue with them, please report it as a bug.
Plus other improvements, the biggest being sharper validation for the Registry provider: only the types your code actually adds are marked "may be supplied".

New Features:
- Added AI skills for Unity AI Assistant and other coding agents.
- A single provider can now give a `Warm` member both of its dependencies (at once and later), through `Request.WarmPart`.
- Explain and the Dependencies window show both parts of a `Warm` member.
- Validation reads your code's registry `Add` calls: a member only a registry could supply shows as Missing when no code adds its type.

Changes:
- A missing `Optional` member shows in violet and blocks neither a build nor Play mode. A missing required member shows as Will Fail.
- Status colors match Unity's error and warning colors on the dark skin.
- The provider list's + menu lists only `[Serializable]` provider classes.

Bug Fixes:
- With Domain Reload off, addressable assets load again after entering or leaving Play mode.
- Unity's generated script table no longer shows in the Dependencies window under Inject by Default.
- Selvage compiles in a project without the Test Framework package.

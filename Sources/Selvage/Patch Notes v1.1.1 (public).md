No breaking changes!
Selvage now supports Unity 6.7.

New:
- Code analysis warns when Unity's [AutoStaticsCleanup] is on an injected static field, because it can empty the field during Play mode (SLV0110).

Bug Fixes:
- With Domain Reload off, static fields no longer hold a destroyed script after entering or exiting Play mode.
- A static Manual field injected by name no longer keeps its dependency from one Play session to the next.
- Selvage's files and the static fields it injects no longer show static field warnings (UAL0010 and UAL0013) in the Console on Unity 6.7.

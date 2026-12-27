No breaking changes!
Verified on Unity 6.7.

Changes:
- Leak detection covers the screen, graphics device and Input System members added in Unity 6.7.

Bug Fixes:
- Play mode tests run in players again: v1.0.0 stopped their build with a compile error (CS0117, IsJoystickPreconfigured). Released games were never affected.
- Unity 6.7 no longer shows static cleanup warnings (UAL0010, UAL0013) on Understudy's code.

---
layout: page
title: Infinite Value
permalink: /infinite-value/
image: /assets/images/infinite-value-social.jpg
description: "Numbers of any size and precision in Unity. Behaves like a primitive type, works in real-time, and is fully configurable. Perfect for incremental games, RPGs, and monetary systems."
software:
  store_url: https://assetstore.unity.com/packages/tools/utilities/infinite-value-bigdecimal-194963
---

{% include media-gallery.html %}

**Numbers of any size and precision in Unity. Behaves like a primitive type, works in real-time, and is fully configurable. Perfect for incremental games, RPGs, and monetary systems.**

## Description

`InfVal` is an arbitrary-precision number type for Unity.

It stores any integer or decimal value and behaves like a primitive: full arithmetic, comparison, and bitwise operators, implicit casts from all numeric types, and direct inspector support.

Designed for real-time use and fully serializable.

Perfect for incremental games, RPGs, or any system where standard numeric types overflow or lose precision.

## Features

- **Arbitrary precision**: integer or decimal with any digit count; values up to ~±10^4,294,967,295 with precision down to 10^−2,147,483,648
- **Primitive-like API**: arithmetic (`+`, `-`, `*`, `/`, `%`), bitwise, and comparison operators; implicit casts from all numeric primitives
- **Formatter system**: 5 built-in formatters (Manual, Scientific, Alphabetic, Culture-aware with native East Asian units, Conway-Guy number names) and a custom formatter interface; assign formatters project-wide or per component
- **Inspector drawer**: edit values directly, access raw digits and exponent, call transform methods with one click, and view all read-only properties, all sections configurable
- **Input field component**: `InfValInputField` turns any `InputField` or `TMP_InputField` into an `InfVal` field with validation modes, sign constraints, and per-component formatter override
- **Math & interpolation**: 30+ methods in `MathInfVal` (Abs, Pow, Sqrt, Log, Clamp, RandomRange, ...) and 10+ interpolation modes in `InterpolateInfVal` including ease in/out and angle variants
- **Performant**: explicit precision control, `in`-parameter passing, and `ToString()` caching keep real-time use efficient
- **Full sources**: all scripts included with comments and summaries

## Content

- **Infinite value type**: the `InfVal` struct separated in multiple files
- **Formatter system**: `IInfValFormatter`, `FormatterAsset`, 5 built-in formatters
- **Support classes**: `MathInfVal`, `InterpolateInfVal`, `InfValInputField` UI component
- **Tests**: NUnit test suite and custom randomized bulk tests
- **Demo**: a complete clicker-game demo with a save system, a scriptable-object database, and reusable UI scripts

## Requirements

Unity 6.0+.

Need an older version? [Contact me](mailto:justetools@gmail.com), it can be easily backported.

## Documentation

<a href="/infinite-value/user-manual/" class="asset-store-btn">User Manual</a>
<a href="/infinite-value/public-api/" class="asset-store-btn">Public API</a>

## Get It

<a href="https://assetstore.unity.com/packages/tools/utilities/infinite-value-bigdecimal-194963" class="asset-store-btn">View on Unity Asset Store</a>
<a href="https://justetools.itch.io/infinite-value" class="asset-store-btn new-tab" target="_blank" rel="noopener">Play Demo<span class="visually-hidden"> (opens in a new tab)</span></a>

## Support

<a href="/contact/?package=infinite-value&amp;category=bug" class="asset-store-btn">Report a bug</a>
<a href="/contact/?package=infinite-value&amp;category=question" class="asset-store-btn">Ask a question</a>

## Patch Notes

<details class="patch-note" open>
<summary><strong>v2.3.1</strong> <span class="patch-date">December 27, 2026</span></summary>
<div class="patch-note-body" markdown="1">

Verified on Unity v6.7, no code changes.

</div>
</details>

<details class="patch-note">
<summary><strong>v2.3.0</strong> <span class="patch-date">October 8, 2026</span></summary>
<div class="patch-note-body" markdown="1">

A new Bulk Tests toggle to ignore the precision limits of system types revealed some mostly exotic bugs that are now fixed. Also added a Conway-Guy style formatter.

New Features:
- **`ConwayGuyFormatter`**: writes values with their names, at any size: `12.35 Thousand`, `1.5 Million`, `2.3 Quinquadecillion`, `150 Millionths`. Short or long scale, and parsing reads the names back.
- **`MathInfVal.RandomIntegerRange`**: returns a whole number. `RandomRange` keeps the decimals of its most precise bound, so `RandomRange(0, 9)` can return `4.271093804`.
- Bulk Tests: an **Ignore System Type Limits** toggle passes differences that come from the precision of `float`, `double`, or `decimal`.
- Improved documentation format, matching the other Juste Tools packages.

Breaking Changes:
- `Pow(0, n)` and `NthRoot(0, n)` with a negative `n` throw `DivideByZeroException` instead of returning 0.
- Converting a NaN or infinite `float` or `double` to an `InfVal` throws `ArgumentException` instead of giving 0.

Bug Fixes:
- Division fills the precision of the more precise operand: `new InfVal("1") / new InfVal(3)` gives `0.3333333333`, not `0.3000000000`.
- Subtraction keeps the digits the result has room for: at a precision of 2, `10 - 0.5` gives `9.5`, not `10`.
- Bitwise and shift operators and `isEven` work on values built from integers, and their results keep their precision.
- More accurate `Log`, `Pow`, `NthRoot`, and casts to `float` and `double`.
- Fixes to `Approximately`, `RandomRange`, `Repeat`, `PingPong`, `DeltaAngle`, `NextPowerOfTwo`, and `PreviousPowerOfTwo`.
- The Bulk Tests window no longer freezes, and the input field rejects a second decimal point.

</div>
</details>

<details class="patch-note">
<summary><strong>v2.2.0</strong> <span class="patch-date">August 29, 2026</span></summary>
<div class="patch-note-body" markdown="1">

New Features:
- **Decimal limit**: formatters can now cap the decimals they display, with `limitDisplayedDecimals` and `maxDisplayedDecimals`. Off by default. Combined with `maxDisplayedDigits` and `keepTrailingZeros` it gives a constant width in the small range and unit suffixes in the large one: `0.00`, `0.02`, `0.10`, `1.50`, `12.3`, `999`, `10.1k`, `1.23M`.
- **Formatting into parts**: `Format` can fill a `List<string>` with the pieces of a value instead of returning one string, for laying the number and its unit out separately: `["10.1", "k"]`, `["1.23", "e", "-6"]`, `["999"]`. Available on `InfVal` and on any `IInfValFormatter`.
- **`MathInfVal.Round(value, decimals)`**: round to a chosen number of digits after the decimal point.
- Inspector: `maxDisplayedDecimals` only appears once `limitDisplayedDecimals` is ticked, and `maxDisplayedDigits` shows `(unlimited)` when set to 0.

Breaking Changes:
- The last displayed digit is now rounded instead of truncated, matching how `float`, `double`, and `decimal` format themselves. Stored values are untouched, but a display can now read slightly above the stored value, so compare stored values rather than their displayed form.
- A formatter with a decimal limit set is lossy by design. Leave the limit off on formatters bound to an `InfValInputField`, whose text round trips through it.

Bug Fixes:
- `keepTrailingZeros` no longer pushes small values into scientific notation (`0.100` was shown as `1.00e-1`).
- A formatter with `maxDisplayedDigits` left unlimited now uses its unit suffixes instead of falling back to scientific notation: `10000` with `forceAbbreviation` gives `10k`, not `1e+4`.
- Group separators in the fractional part are placed correctly when the decimal separator and the group separator have different lengths.

</div>
</details>

<details class="patch-note">
<summary><strong>v2.1.0</strong> <span class="patch-date">June 21, 2026</span></summary>
<div class="patch-note-body" markdown="1">

Breaking Changes:
- Casting an `InfVal` to `float`, `double`, or `decimal` now throws when the value is too big to fit, instead of silently returning 0. Values that fit are unaffected.

Bug Fixes:
- Fixed `Sqrt` returning wrong results for some values.
- Improved `NthRoot`: more accurate, much faster, and now handles roots of negative numbers correctly.
- Equal values (like `5` and `5.0`) now work reliably as `Dictionary` and `HashSet` keys.
- `ToString`, `Parse`, and `TryParse` no longer fail when given no formatter; they now use the one set in `Configuration`.
- Saved values are no longer affected by the computer's language settings, preventing corruption when sharing a project.
- Fixed `InfValInputField` registering its callbacks multiple times and not cleaning them up.
- An invalid or unavailable `Culture` no longer causes an error; it falls back to a default.

</div>
</details>

<details class="patch-note">
<summary><strong>v2.0.0</strong> <span class="patch-date">June 1, 2026</span></summary>
<div class="patch-note-body" markdown="1">

New Features:
- **Formatter system**: format and parse behavior is now driven by `IInfValFormatter` implementations, wrapped in a `FormatterAsset` (`ScriptableObject`). Assign a `FormatterAsset` to `Configuration` or `InfValInputField` in the Inspector. Create one via `Assets > Create > Infinite Value > Formatter`. Four built-in formatters are provided:
  - `ManualFormatter`: fully explicit; configure unit list, separators, exponent marker, digit count, and display flags.
  - `ScientificFormatter`: always formats as scientific notation (e.g. `1.23e+6`); configurable decimal separator, exponent marker, digit count, and trailing zeros.
  - `AlphabeticFormatter`: idle-game style with letter suffixes (`1.23a`, `4.56b`, ..., `1.00aa`); configurable alphabet, separators, digit count, and trailing zeros.
  - `CultureFormatter`: derives separators from a `Culture`; uses native East Asian units (`万/億...`, `만/억...`, `万/亿...`) with 4-digit stepping for `ja-*`, `ko-*`, and `zh-*` locales, and Western units (`k/M/G...`) for all others.
- **`IInfValFormatter`**: implement this interface to create a fully custom formatter. Requires `Format(in InfVal)`, `TryParse(string, out InfVal)`, and `IsValidPartialInput(string)`.
- **`InfValFormatHelper`**: static utility class for use when implementing `IInfValFormatter`. Provides `Format`, `TryParse`, `Parse`, `IsValidPartialInput`, `GetDecimalSeparator`, `GetGroupSeparator`, `AreUnitsValid`, and `defaultExponentMarkers`.
- **`InfValInputField.activeFormatter`**: read-only property returning the component's assigned formatter, falling back to `Configuration.defaultFormatter`.

Breaking Changes:
- **Formatter system replaces format settings**: all per-formatter options previously scattered across `Configuration` and `InfValInputField` have been removed. Assign a `FormatterAsset` to the `Default Formatter` field on `Configuration`, or to the `Formatter` field on `InfValInputField`. Fields removed:
  - `Configuration`: `maxDisplayedDigits`, `unitsList`, `displayOptions`, and all decimal/separator/exponent/culture format settings.
  - `InfValInputField`: `useCustomUnits`, `unitsList`, `useCustomCulture`, `culture`, `useCustomMaxDisplayedDigits`, `maxDisplayedDigits`, `useCustomDisplayOptions`, `displayOptions`.
- **`InfVal.ToString` overloads removed**: `ToString(int, string[], DisplayOption, ...)` and all related overloads are gone. Use `ToString(IInfValFormatter)` or the no-arg `ToString()` which uses `Configuration.defaultFormatter`.
- **Parse API simplified**: `Parse`, `TryParse` overloads taking `string[]` or `IFormatProvider` are gone. `ParseOrDefault` is fully removed.
- **`DisplayOption` enum removed**.
- **Integer constructors**: when no `precision` argument is provided, the resulting `InfVal` now has its precision set to the maximum digit count of the source type (e.g. 10 for `int`) instead of the actual digit count of the value. Pass an explicit `precision` to restore the old behavior.
- **`MathInfVal.Approximately`**: parameter renamed from `precision` to `significantDigits`. Only affects code using named arguments.
- **`Configuration` asset moved**: from `<Infinite Value package folder>/Resources/Configuration.asset` to `Assets/Resources/Infinite Value Configuration.asset`. Re-apply your settings to the new asset, which is created automatically on the first domain reload after upgrading.
- **`operator ++` and `operator --` removed**: use `value + 1` / `value - 1` instead.

Bug Fixes:
- Comparison operators (`<`, `>`, `<=`, `>=`) and `CompareTo` now correctly order negative values of different magnitudes (e.g. `-10 < -1` previously returned `false`).
- `MathInfVal.MaxExponent`, `MinExponent`, `MaxPrecision`, and `MinPrecision` (`params` overloads): the accumulation loop read back `.exponent`/`.precision` of `InfVal` representations of the loop indices instead of the original integers, producing incorrect results.
- `MathInfVal.Approximately`: did not account for the magnitude of the values; values with identical significant digits but different exponents (e.g. `1.23e5` vs. `1.23e6`) were incorrectly considered approximately equal.
- `MathInfVal.RandomRange`: now throws `ArgumentException` if `min > max` (previously silently swapped them); calling this repeatedly in the same frame no longer returns the same value every time.
- `MathInfVal.Repeat` and `PingPong`: now throw `ArgumentException` if `length` is zero (previously threw `DivideByZeroException`).
- `InterpolateInfVal.InverseLinear`: now throws `ArgumentException` if `min == max` (previously returned `NaN` or infinity).

</div>
</details>

<details class="patch-note">
<summary><strong>v1.2.1</strong> <span class="patch-date">September 12, 2023</span></summary>
<div class="patch-note-body" markdown="1">

- Fixed the Pow method, which could provide wrong results in some cases
- Greatly improved the precision of Pow and NthRoot methods when used with a negative second parameter

</div>
</details>

<details class="patch-note">
<summary><strong>v1.2.0</strong> <span class="patch-date">June 15, 2023</span></summary>
<div class="patch-note-body" markdown="1">

Potentially breaking changes:
- Addition of assembly assets (runtime and editor)
- Explicit implementations for IConvertible and ISerializationCallbackReceiver interfaces
- Casting from string to InfVal is now explicit only
- Removal of the #define based configuration

Major:
- Fixed browser demo
- Optimized Log methods for both large and small values, resulting in improved performance across all cases
- Significantly enhanced Pow method performance in edge cases (up to 10,000 times faster!)

Minor:
- Modified folder hierarchy
- Improved existing comments and added summaries
- Unit test window: adjusted success color to match the pro skin, replaced nested classes with private classes
- Introduced MathBigInteger internal class
- Implemented various small optimizations

Other:
- Updated documentation and API to reflect the aforementioned changes

</div>
</details>

<details class="patch-note">
<summary><strong>v1.1.0</strong> <span class="patch-date">May 26, 2021</span></summary>
<div class="patch-note-body" markdown="1">

This update makes the InfVal structure conserve precision instead of exponent, which is similar to what primitive value types do and simpler to use in most cases. Old usage can still be done using the ToExponent method. It makes the easiest way to use the structure also the most optimized way, allowing you to work with gigantic numbers.

- Constructors and casts now take a precision instead of an exponent as a second parameter. Also added a new constructor and cast taking an InfVal as a first parameter
- Arithmetic operations now conserve the highest precision instead of the lowest exponent
- The CalcType enum no longer exists. The Add, Sub, Mul and Div methods have been deleted because they are no longer required, and the Pow, Sqrt and NthRoot methods now take a bool argument instead of a CalcType
- The ToExp method is renamed to ToExponent; it now accepts an optional bool as a second argument that lets you edit the exponent without changing the digits
- Changing the exponent property has been optimized
- The inspector drawer now has a maximum count of digits displayed and can be used to call the ToPrecision method
- Updated the demo, unit tests window, documentation and API to reflect these changes

</div>
</details>

<details class="patch-note">
<summary><strong>v1.0.0</strong> <span class="patch-date">May 6, 2021</span></summary>
<div class="patch-note-body" markdown="1">

Initial release.

</div>
</details>

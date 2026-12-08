# init(attoseconds:)

**Framework**: Swift  
**Kind**: init  
**Role**: Initializer

Construct a `Duration` from the given number of attoseconds.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+
- tvOS 18.0+
- visionOS 2.0+
- watchOS 11.0+

## Declaration

```swift
init(attoseconds: Int128)
```

## Discussion

This directly constructs a `Duration` from the given number of attoseconds.

```swift
let d = Duration(attoseconds: 1_000_000_000_000_000_000)
print(d) // 1.0 seconds
```

## Parameters

- `attoseconds`: The total duration expressed in attoseconds.

## See Also

### Creating a duration
- [init(secondsComponent: Int64, attosecondsComponent: Int64)](./init%28secondscomponent,attosecondscomponent%29.md)
  Construct a `Duration` by adding attoseconds to a seconds value.
- [static func seconds<T>(T) -> Duration](./seconds%28_%29-311cx.md)
  Construct a `Duration` given a number of seconds represented as a `BinaryInteger`.
- [static func seconds(Double) -> Duration](./seconds%28_%29-5ifzr.md)
  Construct a `Duration` given a number of seconds represented as a `Double` by converting the value into the closest attosecond scale value.
- [static func milliseconds<T>(T) -> Duration](./milliseconds%28_%29-1w328.md)
  Construct a `Duration` given a number of milliseconds represented as a `BinaryInteger`.
- [static func milliseconds(Double) -> Duration](./milliseconds%28_%29-7ledy.md)
  Construct a `Duration` given a number of seconds milliseconds as a `Double` by converting the value into the closest attosecond scale value.
- [static func microseconds(Double) -> Duration](./microseconds%28_%29-1zzcc.md)
  Construct a `Duration` given a number of seconds microseconds as a `Double` by converting the value into the closest attosecond scale value.
- [static func microseconds<T>(T) -> Duration](./microseconds%28_%29-2majo.md)
  Construct a `Duration` given a number of microseconds represented as a `BinaryInteger`.
- [static func nanoseconds<T>(T) -> Duration](./nanoseconds%28_%29-8nsaz.md)
  Construct a `Duration` given a number of nanoseconds represented as a `BinaryInteger`.
- [static func nanoseconds(Double) -> Duration](./nanoseconds%28_%29-1cg32.md)
  Construct a `Duration` given a number of nanoseconds as a `Double` by converting the value into the closest attosecond scale value.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/duration/init(attoseconds:))*
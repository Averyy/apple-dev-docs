# init(secondsComponent:attosecondsComponent:)

**Framework**: Swift  
**Kind**: init  
**Role**: Initializer

Construct a `Duration` by adding attoseconds to a seconds value.

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.0+
- macOS 13.0+
- tvOS 16.0+
- visionOS 1.0+
- watchOS 9.0+

## Declaration

```swift
init(secondsComponent: Int64, attosecondsComponent: Int64)
```

## Discussion

This is useful for when an external decomposed components of a `Duration` has been stored and needs to be reconstituted. Since the values are added no precondition is expressed for the attoseconds being limited to 1e18.

```swift
  let d1 = Duration(
    secondsComponent: 3, 
    attosecondsComponent: 123000000000000000)
  print(d1) // 3.123 seconds

  let d2 = Duration(
    secondsComponent: 3, 
    attosecondsComponent: -123000000000000000)
  print(d2) // 2.877 seconds

  let d3 = Duration(
    secondsComponent: -3, 
    attosecondsComponent: -123000000000000000)
  print(d3) // -3.123 seconds
```

## Parameters

- `secondsComponent`: The seconds component portion of the `Duration` value.
- `attosecondsComponent`: The attosecond component portion of the `Duration` value.

## See Also

### Creating a duration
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
- [init(attoseconds: Int128)](./init%28attoseconds%29.md)
  Construct a `Duration` from the given number of attoseconds.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/duration/init(secondscomponent:attosecondscomponent:))*
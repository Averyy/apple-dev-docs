# addingTimeInterval(_:)

**Framework**: Foundation  
**Kind**: method  
**Role**: Instance Method

Returns a new date object that is set to a given number of seconds relative to the receiver.

**Availability**:
- iOS 2.0+
- iPadOS 2.0+
- Mac Catalyst 13.1+
- macOS 10.6+
- tvOS 9.0+
- visionOS 1.0+
- watchOS 2.0+

## Declaration

```swift
func addingTimeInterval(_ ti: TimeInterval) -> Self
```

```objc
- (instancetype) dateByAddingTimeInterval:(NSTimeInterval) ti;
```

## Return Value

A new `NSDate` object that is set to `seconds` seconds relative to the receiver. The date returned might have a representation different from the receiver’s.

## Parameters

- `ti`: The number of seconds to add to the receiver. Use a negative value for seconds to have the returned object specify a date before the receiver.

## See Also

### Related Documentation
- [convenience init(timeInterval: TimeInterval, since: Date)](./init%28timeinterval,since%29.md)
  Returns a date object initialized relative to another given date by a given number of seconds.
- [func timeIntervalSince(Date) -> TimeInterval](./timeintervalsince%28_%29.md)
  Returns the interval between the receiver and another given date.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/nsdate/addingtimeinterval(_:))*
# timedWriteTimeout

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

Controls whether the write is a timed write.

**Availability**:
- iOS 16.1+
- iPadOS 16.1+
- Mac Catalyst 16.1+
- macOS 13.0+
- tvOS 16.1+
- visionOS 1.0+
- watchOS 9.1+

## Declaration

```swift
@NSCopying
var timedWriteTimeout: NSNumber? { get set }
```

```objc
@property (nonatomic, copy, nullable) NSNumber * timedWriteTimeout;
```

## Discussion

If nil (the default value), a regular write is done for attributes that do not require a timed write and a timed write with some default timed request timeout is done for attributes that require a timed write.

If not nil, a timed write is done, with the provided value used as the timed request timeout.  The value should be chosen small enough to provide the desired security properties but large enough that it will allow a round-trip from the sever to the client (for the status response and actual write request) within the timeout window.

This value is specified in milliseconds.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrwriteparams/timedwritetimeout)*
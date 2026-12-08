# error

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

If this specific path resulted in an error, the error (in the MTRInteractionErrorDomain or MTRErrorDomain) that corresponds to this path.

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
var error: (any Error)? { get }
```

```objc
@property (nonatomic, copy, readonly, nullable) NSError * error;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrattributereport/error)*
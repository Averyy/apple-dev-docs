# MTRValuesHandler

**Framework**: Matter  
**Kind**: typealias  
**Role**: Type Alias

A handler that receives the resulting values or an error from a device controller request over XPC.

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.1+
- macOS 13.0+
- tvOS 16.0+
- visionOS 1.0+
- watchOS 9.0+

## Declaration

```swift
typealias MTRValuesHandler = (Any?, (any Error)?) -> Void
```

```c
typedef void (^)(id, NSError *) MTRValuesHandler;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrvalueshandler)*
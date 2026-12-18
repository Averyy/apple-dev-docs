# ResponseHandler

**Framework**: Matter  
**Kind**: typealias  
**Role**: Type Alias

A handler that receives a value or an error. The framework no longer uses this type.

**Availability**:
- iOS 16.1+ - Deprecated in 16.4
- iPadOS 16.1+ - Deprecated in 16.4
- Mac Catalyst 16.1+ - Deprecated in 16.4
- macOS 13.0+ - Deprecated in 13.3
- tvOS 16.1+ - Deprecated in 16.4
- visionOS 1.0+ - Deprecated in 1.0
- watchOS 9.1+ - Deprecated in 9.4

> **Deprecated**: ResponseHandler is not used

## Declaration

```swift
typealias ResponseHandler = (Any?, (any Error)?) -> Void
```

```c
typedef void (^)(id, NSError *) ResponseHandler;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/responsehandler)*
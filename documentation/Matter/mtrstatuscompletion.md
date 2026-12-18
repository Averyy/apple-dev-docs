# MTRStatusCompletion

**Framework**: Matter  
**Kind**: typealias  
**Role**: Type Alias

A handler that the framework calls when an operation completes, with an error if the operation fails.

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
typealias MTRStatusCompletion = ((any Error)?) -> Void
```

```c
typedef void (^)(NSError *) MTRStatusCompletion;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrstatuscompletion)*
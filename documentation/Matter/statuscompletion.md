# StatusCompletion

**Framework**: Matter  
**Kind**: typealias  
**Role**: Type Alias

A handler that reports the completion of an operation, with an error if the operation fails.

**Availability**:
- iOS 16.1+ - Deprecated in 16.4
- iPadOS 16.1+ - Deprecated in 16.4
- Mac Catalyst 16.1+ - Deprecated in 16.4
- macOS 13.0+ - Deprecated in 13.3
- tvOS 16.1+ - Deprecated in 16.4
- visionOS 1.0+ - Deprecated in 1.0
- watchOS 9.1+ - Deprecated in 9.4

> **Deprecated**: Please use MTRStatusCompletion instead

## Declaration

```swift
typealias StatusCompletion = ((any Error)?) -> Void
```

```c
typedef void (^)(NSError *) StatusCompletion;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/statuscompletion)*
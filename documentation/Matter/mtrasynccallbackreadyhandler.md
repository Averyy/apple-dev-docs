# MTRAsyncCallbackReadyHandler

**Framework**: Matter  
**Kind**: typealias  
**Role**: Type Alias

A handler that an asynchronous callback work queue calls when a work item is ready to run, passing the queue’s context and the retry count.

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
typealias MTRAsyncCallbackReadyHandler = (Any, Int) -> Void
```

```c
typedef void (^)(id, unsigned long) MTRAsyncCallbackReadyHandler;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrasynccallbackreadyhandler)*
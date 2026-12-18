# MTRSetLogCallback(_:_:)

**Framework**: Matter  
**Kind**: func  
**Role**: Function

Sets a handler that receives log messages from the Matter stack.

**Availability**:
- iOS 16.4+
- iPadOS 16.4+
- Mac Catalyst 16.4+
- macOS 13.3+
- tvOS 16.4+
- visionOS 1.0+
- watchOS 9.4+

## Declaration

```swift
func MTRSetLogCallback(_ logTypeThreshold: MTRLogType, _ callback: MTRLogCallback?)
```

```c
extern void MTRSetLogCallback(MTRLogType logTypeThreshold, MTRLogCallback callback);
```

## Discussion

The framework can call the handler concurrently and from arbitrary threads. Do not call back into any Matter API from the handler, directly or indirectly, and do not block the calling thread for a non-trivial amount of time.

## Parameters

- `logTypeThreshold`: The highest log type to deliver. Only messages up to and including this log type reach the callback.
- `callback`: The handler to call, or `nil` to disable the log callback.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrsetlogcallback(_:_:))*
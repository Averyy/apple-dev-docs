# init(_:)

**Framework**: AudioAccessoryKit  
**Kind**: init  
**Role**: Initializer

Initializes a head-tracking feature with a handler factory that you provide.

**Availability**:
- iOS 27.0+

## Declaration

```swift
init(_ handlerFactory: @escaping @Sendable () -> any AudioAccessoryHeadTracking.Handler)
```

## Discussion

The framework calls this closure once for every new head-tracking session to provide each session its own handler.

## Parameters

- `handlerFactory`: A closure that returns a new [`AudioAccessoryHeadTracking.Handler`](./handler.md) instance for each session that starts.


---

*[View on Apple Developer](https://developer.apple.com/documentation/audioaccessorykit/audioaccessoryheadtracking/init(_:))*
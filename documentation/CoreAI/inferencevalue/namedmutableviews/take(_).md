# take(_:)

**Framework**: Core AI  
**Kind**: method  
**Role**: Instance Method

Takes the mutable view for the specified value.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+
- watchOS 27.0+

## Declaration

```swift
mutating func take(_ valueName: String) -> InferenceValue.MutableView?
```

## Return Value

A mutable view of the value, or `nil` if no value with the specified name exists.

## Discussion

Each value can only be taken once. Requesting the same value again produces a fatal error.

## Parameters

- `valueName`: The name of the value to take.


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/inferencevalue/namedmutableviews/take(_:))*
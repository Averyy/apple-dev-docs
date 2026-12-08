# target

**Framework**: App Intents  
**Kind**: property  
**Role**: Instance Property

The entities to delete.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- tvOS 27.3+
- visionOS 27.3+
- watchOS 27.3+

## Declaration

```swift
var target: Self.Target { get }
```

## Discussion

The default implementation returns [`entities`](./entities.md). It requires `Target` to be `[Entity]`, which is the default; an intent that declares a different `Target` must implement `target`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appintents/deleteintent/target-5b0ss)*
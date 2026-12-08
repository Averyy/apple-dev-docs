# entities

**Framework**: App Intents  
**Kind**: property  
**Role**: Instance Property

The entities to delete: the elements of [`target`](./target-1cesv.md).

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
var entities: [Self.Entity] { get }
```

Available when `Entity` is `Self.Target.Element`, `Target` conforms to `Sequence`, and `Target.Element` is `Self.Target.ValueType`.

## Discussion

When `target` is a set, the order of the entities is unspecified.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appintents/deleteintent/entities-5etox)*
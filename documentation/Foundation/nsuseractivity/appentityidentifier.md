# appEntityIdentifier

**Framework**: Foundation  
**Kind**: property  
**Role**: Instance Property

The identifier of an app entity that you associate with the user activity.

**Availability**:
- iOS 18.2+
- iPadOS 18.2+
- Mac Catalyst 18.2+
- macOS 15.2+
- tvOS 18.2+
- visionOS 2.2+
- watchOS 11.2+

## Declaration

```swift
var appEntityIdentifier: EntityIdentifier? { get set }
```

## Discussion

By associating an app entity with a user activity, you make the entity available to Siri and Apple Intelligence. To clear the association with the app entity, set `appEntityIdentifier` to `nil`.

For more information, refer to [Providing contextual cues to Apple Intelligence and Siri](../../AppIntents/providing-contextual-cues-to-apple-intelligence-and-siri.md) and [App Intents](../../AppIntents/AppIntents.md).

## See Also

### Specifying app identifiers
- [var targetContentIdentifier: String?](./targetcontentidentifier.md)
  A string that identifies the user activity’s content.
- [var externalMediaContentIdentifier: String?](./externalmediacontentidentifier.md)
  A unique identifier from the app’s media content catalog for the currently displayed media item.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/nsuseractivity/appentityidentifier)*
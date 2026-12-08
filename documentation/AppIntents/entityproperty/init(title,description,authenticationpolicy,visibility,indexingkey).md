# init(title:description:authenticationPolicy:visibility:indexingKey:)

**Framework**: App Intents  
**Kind**: init  
**Role**: Initializer

Creates an app intent entity property.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- visionOS 27.3+

## Declaration

```swift
convenience init(title: LocalizedStringResource? = nil, description: LocalizedStringResource? = nil, authenticationPolicy: IntentAuthenticationPolicy? = nil, visibility: IntentVisibility? = nil, indexingKey: PartialKeyPath<CSSearchableItemAttributeSet>)
```

Available when `Value` conforms to `_IntentValue` and `Sendable`.

## Parameters

- `title`: A word or short phrase summarizing this property.
- `description`: A string that explains to the system what the property represents and what role it plays.
- `authenticationPolicy`: An authentication policy that the system enforces when accessing the property, or `nil` to apply the entity’s default policy.
- `visibility`: An option that configures how the property is available to system features, if at all, or `nil` to apply the [`default`](../intentvisibility/default.md) visibility.
- `indexingKey`: A Spotlight attribute set key mapping for this property.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appintents/entityproperty/init(title:description:authenticationpolicy:visibility:indexingkey:))*
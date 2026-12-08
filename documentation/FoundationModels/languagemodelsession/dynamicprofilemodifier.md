# LanguageModelSession.DynamicProfileModifier

**Framework**: Foundation Models  
**Kind**: protocol  
**Role**: Protocol

A protocol for creating reusable wrappers around dynamic profile content.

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
protocol DynamicProfileModifier
```

## Mentions

- [Composing dynamic sessions with instructions and profiles](../composing-dynamic-sessions-with-instructions-and-profiles.md)

## Topics

### Implementing a profile modifier
- [func body(content: Self.Content) -> Self.Body](./dynamicprofilemodifier/body%28content%29.md)
  The content of the dynamic profile modifier.
- [LanguageModelSession.DynamicProfileModifier.Content](./dynamicprofilemodifier/content.md)
  The type of dynamic profile content that this modifier wraps.
- [associatedtype Body : LanguageModelSession.DynamicProfile](./dynamicprofilemodifier/body.md)
  The type of dynamic profile modifier that represents this modifier.
- [LanguageModelSession.DynamicProfileModifier.SessionProperty](./dynamicprofilemodifier/sessionproperty.md)
  A property wrapper that provides access to a session property from within a dynamic profile modifier.
- [LanguageModelSession.DynamicProfileModifier.DynamicProfile](./dynamicprofilemodifier/dynamicprofile.md)
  The dynamic profile type that a modifier’s body returns.

## See Also

### Modifying a profile
- [func modifier<Modifier>(Modifier) -> some LanguageModelSession.DynamicProfile](./dynamicprofile/modifier%28_%29.md)
  Applies a modifier to the dynamic profile.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/languagemodelsession/dynamicprofilemodifier)*
# modifier(_:)

**Framework**: Foundation Models  
**Kind**: method  
**Role**: Instance Method

Applies a modifier to the dynamic profile.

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
func modifier<Modifier>(_ modifier: Modifier) -> some LanguageModelSession.DynamicProfile where Modifier : LanguageModelSession.DynamicProfileModifier
```

## See Also

### Modifying a profile
- [LanguageModelSession.DynamicProfileModifier](../dynamicprofilemodifier.md)
  A protocol for creating reusable wrappers around dynamic profile content.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/languagemodelsession/dynamicprofile/modifier(_:))*
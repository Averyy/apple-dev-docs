# LanguageModelSession.ConditionalDynamicProfile

**Framework**: Foundation Models  
**Kind**: struct  
**Role**: Structure

A dynamic profile that resolves to one of two profiles, depending on a condition.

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
struct ConditionalDynamicProfile<TrueContent, FalseContent> where TrueContent : LanguageModelSession.DynamicProfile, FalseContent : LanguageModelSession.DynamicProfile
```

## Relationships

### Conforms To
- [LanguageModelSession.DynamicProfile](./dynamicprofile.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/languagemodelsession/conditionaldynamicprofile)*
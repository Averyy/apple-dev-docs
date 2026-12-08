# LanguageModelSession.DynamicProfileBuilder

**Framework**: Foundation Models  
**Kind**: struct  
**Role**: Structure

A type that represents a dynamic profile builder.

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
@resultBuilder
struct DynamicProfileBuilder
```

## Mentions

- [Composing dynamic sessions with instructions and profiles](../composing-dynamic-sessions-with-instructions-and-profiles.md)

## Topics

### Building a dynamic profile
- [static func buildBlock<T>(T) -> T](./dynamicprofilebuilder/buildblock%28_%29.md)
  Creates a builder with a block.
- [static func buildEither<TrueContent, FalseContent>(first: TrueContent) -> LanguageModelSession.ConditionalDynamicProfile<TrueContent, FalseContent>](./dynamicprofilebuilder/buildeither%28first%29.md)
  Creates a builder with the first component.
- [static func buildEither<TrueContent, FalseContent>(second: FalseContent) -> LanguageModelSession.ConditionalDynamicProfile<TrueContent, FalseContent>](./dynamicprofilebuilder/buildeither%28second%29.md)
  Creates a builder with the second component.
- [static func buildLimitedAvailability(some LanguageModelSession.DynamicProfile) -> LanguageModelSession.AnyDynamicProfile](./dynamicprofilebuilder/buildlimitedavailability%28_%29.md)
  Creates a builder with a limited availability dynamic profile.

## See Also

### Building a profile
- [LanguageModelSession.DynamicProfile.DynamicProfile](./dynamicprofile/dynamicprofile.md)
  The dynamic profile type that a dynamic profile’s body composes.
- [LanguageModelSession.DynamicProfile.Profile](./dynamicprofile/profile.md)
  The profile type that a dynamic profile activates.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/languagemodelsession/dynamicprofilebuilder)*
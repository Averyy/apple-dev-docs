# Generable(description:)

**Framework**: Foundation Models  
**Kind**: macro  
**Role**: Macro

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+
- macOS 26.0+
- tvOS 27.0+
- visionOS 26.0+
- watchOS 27.0+

## Declaration

```swift
@attached(extension, conformances: Generable, names: named(init(_:)), named(generatedContent))
@attached(member, names: arbitrary) macro Generable(description: String? = nil)
```

## Mentions

- [Generating Swift data structures with guided generation](./generating-swift-data-structures-with-guided-generation.md)

## See Also

### Guided generation
- [Generating Swift data structures with guided generation](./generating-swift-data-structures-with-guided-generation.md)
  Create robust apps by describing output you want programmatically.
- [Adding intelligent app features with generative models](./adding-intelligent-app-features-with-generative-models.md)
  Build robust apps with guided generation and tool calling by adopting the Foundation Models framework.
- [Generate dynamic game content with guided generation and tools](./generate-dynamic-game-content-with-guided-generation-and-tools.md)
  Make gameplay more lively with AI generated dialog and encounters personalized to the player.
- [macro Guide(description: String)](./guide%28description%29.md)
- [protocol Generable](./generable.md)
  A type that the model uses when responding to prompts.
- [struct GenerationSchema](./generationschema.md)
  A type that describes the properties of an object and any guides on their values.
- [struct DynamicGenerationSchema](./dynamicgenerationschema.md)
  The dynamic counterpart to the generation schema type that you use to construct schemas at runtime.
- [struct GeneratedContent](./generatedcontent.md)
  A type that represents structured, generated content.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/generable(description:))*
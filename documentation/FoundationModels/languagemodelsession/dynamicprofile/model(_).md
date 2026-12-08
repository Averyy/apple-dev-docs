# model(_:)

**Framework**: Foundation Models  
**Kind**: method  
**Role**: Instance Method

Sets the model.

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
func model(_ model: any LanguageModel) -> some LanguageModelSession.DynamicProfile
```

**Other overloads**:

```swift
func model(_ model: some LanguageModel) -> some LanguageModelSession.DynamicProfile
```

## See Also

### Configuring the model
- [func temperature(Double?) -> some LanguageModelSession.DynamicProfile](./temperature%28_%29.md)
  Sets the model temperature.
- [func samplingMode(GenerationOptions.SamplingMode?) -> some LanguageModelSession.DynamicProfile](./samplingmode%28_%29.md)
  Sets the samping mode.
- [func reasoningLevel(ContextOptions.ReasoningLevel?) -> some LanguageModelSession.DynamicProfile](./reasoninglevel%28_%29.md)
  Sets the reasoning level.
- [func maximumResponseTokens(Int?) -> some LanguageModelSession.DynamicProfile](./maximumresponsetokens%28_%29.md)
  Sets the maximum response tokens.
- [func toolCallingMode(GenerationOptions.ToolCallingMode?) -> some LanguageModelSession.DynamicProfile](./toolcallingmode%28_%29.md)
  Sets the tool-calling mode.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/languagemodelsession/dynamicprofile/model(_:))*
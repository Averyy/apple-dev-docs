# id

**Framework**: Foundation Models  
**Kind**: property  
**Role**: Instance Property

A unique id that is stable for the duration of a generated response.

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
var id: GenerationID?
```

## Discussion

A [`LanguageModelSession`](../languagemodelsession.md) produces instances of [`GeneratedContent`](../generatedcontent.md) that have a non-nil `id`. When you stream a response, the `id` is the same for all partial generations in the response stream.

Instances of [`GeneratedContent`](../generatedcontent.md) that you produce manually with initializers have a nil `id` because the framework didn’t create them as part of a generation.

## See Also

### Inspecting content as it generates
- [var isComplete: Bool](./iscomplete.md)
  A Boolean value that indicates whether the generated content is complete.
- [struct GenerationID](../generationid.md)
  A unique identifier that is stable for the duration of a response, but not across responses.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/generatedcontent/id)*
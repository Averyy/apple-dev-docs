# ConvertibleToGeneratedContent

**Framework**: Foundation Models  
**Kind**: protocol  
**Role**: Protocol

A type that can be converted to generated content.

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
protocol ConvertibleToGeneratedContent : InstructionsRepresentable, PromptRepresentable
```

## Topics

### Getting the generated content
- [var generatedContent: GeneratedContent](./convertibletogeneratedcontent/generatedcontent.md)
  This instance represented as generated content.

## Relationships

### Inherits From
- [InstructionsRepresentable](./instructionsrepresentable.md)
- [PromptRepresentable](./promptrepresentable.md)
### Inherited By
- [Generable](./generable.md)
### Conforming Types
- [GeneratedContent](./generatedcontent.md)
- [ImageReference](./imagereference.md)

## See Also

### Converting between type representations
- [init(_:)](./generatedcontent/init%28_%29.md)
  Creates generated content from another value.
- [init(some ConvertibleToGeneratedContent, id: GenerationID)](./generatedcontent/init%28_,id%29.md)
  Creates content that contains a single value with a custom generation identifier.
- [init<S>(elements: S, id: GenerationID?)](./generatedcontent/init%28elements,id%29.md)
  Creates content representing an array of elements you specify.
- [init(properties: KeyValuePairs<String, any ConvertibleToGeneratedContent>, id: GenerationID?)](./generatedcontent/init%28properties,id%29.md)
  Creates generated content representing a structure with the properties you specify.
- [init<S>(properties: S, id: GenerationID?, uniquingKeysWith: (GeneratedContent, GeneratedContent) throws -> some ConvertibleToGeneratedContent) rethrows](./generatedcontent/init%28properties,id,uniquingkeyswith%29.md)
  Creates generated content from key-value pairs, resolving duplicate keys with a combining closure.
- [init(json: String) throws](./generatedcontent/init%28json%29.md)
  Creates equivalent content from a JSON string.
- [init(kind: GeneratedContent.Kind, id: GenerationID?)](./generatedcontent/init%28kind,id%29.md)
  Creates content with the specified kind and generation identifier.
- [protocol ConvertibleFromGeneratedContent](./convertiblefromgeneratedcontent.md)
  A type that can be initialized from generated content.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/convertibletogeneratedcontent)*
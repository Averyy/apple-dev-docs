# default

**Framework**: Foundation Models  
**Kind**: property  
**Role**: Type Property

The base version of the model.

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+
- macOS 26.0+
- visionOS 26.0+

## Declaration

```swift
static var `default`: SystemLanguageModel { get }
```

## Mentions

- [Generating content and performing tasks with Foundation Models](../generating-content-and-performing-tasks-with-foundation-models.md)

## Discussion

The base model is a generic model that is useful for a wide variety of applications, but is not specialized to any particular use case.

## See Also

### Accessing the model
- [convenience init(useCase: SystemLanguageModel.UseCase, guardrails: SystemLanguageModel.Guardrails)](./init%28usecase,guardrails%29.md)
  Creates a system language model instance for a specific use case.
- [SystemLanguageModel.UseCase](./usecase.md)
  A type that represents the use case for prompting.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/systemlanguagemodel/default)*
# init(useCase:guardrails:)

**Framework**: Foundation Models  
**Kind**: init  
**Role**: Initializer

Creates a system language model instance for a specific use case.

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+
- macOS 26.0+
- visionOS 26.0+

## Declaration

```swift
convenience init(useCase: SystemLanguageModel.UseCase = .general, guardrails: SystemLanguageModel.Guardrails = Guardrails.default)
```

## See Also

### Accessing the model
- [static var `default`: SystemLanguageModel](./default.md)
  The base version of the model.
- [SystemLanguageModel.UseCase](./usecase.md)
  A type that represents the use case for prompting.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/systemlanguagemodel/init(usecase:guardrails:))*
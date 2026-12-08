# buildEither(first:)

**Framework**: Foundation Models  
**Kind**: method  
**Role**: Type Method

Creates a builder with the first component.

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
@export(implementation)
static func buildEither<TrueContent, FalseContent>(first content: TrueContent) -> ConditionalDynamicInstructions<TrueContent, FalseContent> where TrueContent : DynamicInstructions, FalseContent : DynamicInstructions
```

## See Also

### Choosing between instructions
- [struct ConditionalDynamicInstructions](../conditionaldynamicinstructions.md)
  A dynamic instructions type that conditionally selects between two conditions.
- [static func buildEither<TrueContent, FalseContent>(second: FalseContent) -> ConditionalDynamicInstructions<TrueContent, FalseContent>](./buildeither%28second%29.md)
  Creates a builder with the second component.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/dynamicinstructionsbuilder/buildeither(first:))*
# supportsLocale(_:)

**Framework**: Foundation Models  
**Kind**: method  
**Role**: Instance Method

Returns a Boolean value that indicates whether the given locale is supported by the model.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+
- watchOS 27.0+

## Declaration

```swift
nonisolated(nonsending)
final func supportsLocale(_ locale: Locale = Locale.current) async throws -> Bool
```

## Discussion

Use this method over [`supportedLanguages`](./supportedlanguages.md) to check whether the given locale qualifies a person for using this model, as this method also takes language fallbacks into consideration.

## See Also

### Inspecting model capabilities
- [var contextSize: Int](./contextsize.md)
  The maximum context size in tokens supported by the model.
- [var supportedLanguages: Set<Locale.Language>](./supportedlanguages.md)
  Languages that the model supports.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/privatecloudcomputelanguagemodel/supportslocale(_:))*
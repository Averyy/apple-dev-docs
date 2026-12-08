# Guide(description:_:)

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
@attached(peer)
macro Guide<RegexOutput>(description: String? = nil, _ guides: Regex<RegexOutput>)
```

**Other overloads**:

```swift
@attached(peer)
macro Guide<T>(description: String? = nil, _ guides: GenerationGuide<T>...) where T : Generable
```

## See Also

### Creating a guide
- [macro Guide(description: String)](./guide%28description%29.md)
- [macro Guide(key: String, description: String?)](./guide%28key,description%29.md)
- [macro Guide(key:description:_:)](./guide%28key,description,_%29.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/guide(description:_:))*
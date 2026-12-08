# init(criteria:spotlightSearchResults:)

**Framework**: Media Intents  
**Kind**: init  
**Role**: Initializer

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+
- watchOS 27.0+

> **Deprecated**: spotlightSearchResults is no longer used; pass criteria only

## Declaration

```swift
init(criteria: AudioSearch.Criteria, spotlightSearchResults: [Never])
```

## See Also

### Describing audio search results
- [init(criteria: AudioSearch.Criteria)](./init%28criteria%29.md)
  Creates an audio search with a person’s search criteria.
- [var criteria: AudioSearch.Criteria](./criteria-swift.property.md)
  The search criteria for the audio request.
- [AudioSearch.Criteria](./criteria-swift.enum.md)
  The metadata and classification of a person’s audio search that the system provides.
- [static let defaultResolverSpecification: EmptyResolverSpecification<AudioSearch>](./defaultresolverspecification.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/mediaintents/audiosearch/init(criteria:spotlightsearchresults:))*
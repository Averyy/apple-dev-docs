# init(criteria:)

**Framework**: Media Intents  
**Kind**: init  
**Role**: Initializer

Creates an audio search with a person’s search criteria.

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
init(criteria: AudioSearch.Criteria)
```

## Parameters

- `criteria`: The search criteria for the audio request.

## See Also

### Describing audio search results
- [var criteria: AudioSearch.Criteria](./criteria-swift.property.md)
  The search criteria for the audio request.
- [AudioSearch.Criteria](./criteria-swift.enum.md)
  The metadata and classification of a person’s audio search that the system provides.
- [static let defaultResolverSpecification: EmptyResolverSpecification<AudioSearch>](./defaultresolverspecification.md)
- [init(criteria: AudioSearch.Criteria, spotlightSearchResults: [Never])](./init%28criteria,spotlightsearchresults%29.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/mediaintents/audiosearch/init(criteria:))*
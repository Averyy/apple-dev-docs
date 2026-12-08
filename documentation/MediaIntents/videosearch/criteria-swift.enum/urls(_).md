# VideoSearch.Criteria.urls(_:)

**Framework**: Media Intents  
**Kind**: case  
**Role**: Case

URLs that the system provides for matching video content.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- tvOS 27.3+
- visionOS 27.3+

## Declaration

```swift
case urls([URL])
```

## Mentions

- [Responding to media search and playback requests](../../responding-to-media-search-and-playback-requests.md)

## Discussion

The system provides URLs for matching content if:

- A person’s search request includes a URL.
- Spotlight was able to find matching content with a URL you donated to the Spotlight index.
- The system was able to provide URLs for matching video content; for example, from onscreen context.

Use the provided URL in your [`IntentValueQuery`](../../../AppIntents/intentvaluequery.md) implementation to find content and return app entities.

## See Also

### Video search types
- [VideoSearch.Criteria.searchQuery(_:)](./searchquery%28_%29.md)
  The person’s natural-language search query.
- [VideoSearch.Criteria.unspecified](./unspecified.md)
  The request includes a vague search query or no specific search criteria.


---

*[View on Apple Developer](https://developer.apple.com/documentation/mediaintents/videosearch/criteria-swift.enum/urls(_:))*
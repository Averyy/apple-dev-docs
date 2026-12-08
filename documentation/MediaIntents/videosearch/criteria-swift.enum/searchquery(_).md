# VideoSearch.Criteria.searchQuery(_:)

**Framework**: Media Intents  
**Kind**: case  
**Role**: Case

The person’s natural-language search query.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- tvOS 27.3+
- visionOS 27.3+

## Declaration

```swift
case searchQuery(String)
```

## Mentions

- [Responding to media search and playback requests](../../responding-to-media-search-and-playback-requests.md)

## Discussion

A string representation of a person’s search request. Use it in your app’s search infrastructure to find matching content.

## See Also

### Video search types
- [VideoSearch.Criteria.unspecified](./unspecified.md)
  The request includes a vague search query or no specific search criteria.
- [VideoSearch.Criteria.urls(_:)](./urls%28_%29.md)
  URLs that the system provides for matching video content.


---

*[View on Apple Developer](https://developer.apple.com/documentation/mediaintents/videosearch/criteria-swift.enum/searchquery(_:))*
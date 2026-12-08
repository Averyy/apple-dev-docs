# VideoSearch.Criteria.unspecified

**Framework**: Media Intents  
**Kind**: case  
**Role**: Case

The request includes a vague search query or no specific search criteria.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- tvOS 27.3+
- visionOS 27.3+

## Declaration

```swift
case unspecified
```

## Mentions

- [Responding to media search and playback requests](../../responding-to-media-search-and-playback-requests.md)

## Discussion

The person says something like “Play something” without specifying particular content. Provide recommended or recently watched content in your response.

## See Also

### Video search types
- [VideoSearch.Criteria.searchQuery(_:)](./searchquery%28_%29.md)
  The person’s natural-language search query.
- [VideoSearch.Criteria.urls(_:)](./urls%28_%29.md)
  URLs that the system provides for matching video content.


---

*[View on Apple Developer](https://developer.apple.com/documentation/mediaintents/videosearch/criteria-swift.enum/unspecified)*
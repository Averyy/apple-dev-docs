# VideoSearch.Criteria

**Framework**: Media Intents  
**Kind**: enum  
**Role**: Enumeration

The metadata and classification of a person’s video search that the system provides.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- tvOS 27.3+
- visionOS 27.3+

## Declaration

```swift
enum Criteria
```

## Overview

The `Criteria` enum describes the nature of a person’s video search and playback request. A person might speak a natural-language query, provide a direct URL to content, or make a vague request without specifying anything; for example, they might say “Play something”. Inspect the `criteria` to determine how to resolve the person’s request.

## Topics

### Video search types
- [VideoSearch.Criteria.searchQuery(_:)](./criteria-swift.enum/searchquery%28_%29.md)
  The person’s natural-language search query.
- [VideoSearch.Criteria.unspecified](./criteria-swift.enum/unspecified.md)
  The request includes a vague search query or no specific search criteria.
- [VideoSearch.Criteria.urls(_:)](./criteria-swift.enum/urls%28_%29.md)
  URLs that the system provides for matching video content.

## Relationships

### Conforms To
- [Decodable](../../Swift/decodable.md)
- [Encodable](../../Swift/encodable.md)
- [Equatable](../../Swift/equatable.md)
- [Hashable](../../Swift/hashable.md)
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)

## See Also

### Describing video search results
- [init(criteria: VideoSearch.Criteria)](./init%28criteria%29.md)
  Creates a video search with a person’s search criteria.
- [var criteria: VideoSearch.Criteria](./criteria-swift.property.md)
  The search criteria for the video request.


---

*[View on Apple Developer](https://developer.apple.com/documentation/mediaintents/videosearch/criteria-swift.enum)*
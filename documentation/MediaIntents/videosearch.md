# VideoSearch

**Framework**: Media Intents  
**Kind**: struct  
**Role**: Structure

Results and metadata for a person’s video search and playback request with Siri.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- tvOS 27.3+
- visionOS 27.3+

## Declaration

```swift
struct VideoSearch
```

## Mentions

- [Responding to media search and playback requests](./responding-to-media-search-and-playback-requests.md)

## Overview

People use Apple Intelligence and Siri to find and play video. By integrating your app’s video catalog with Apple Intelligence and Siri using the [App Intents](../AppIntents/AppIntents.md) framework, the system forwards search and playback requests to your app, and your app returns video search results and allows the system to play your app’s movies, TV shows, episodes, and so on.

The `VideoSearch` structure captures a person’s video search and playback request — movies, TV shows, episodes, or other video content.

Use `VideoSearch` in your [`IntentValueQuery`](../AppIntents/intentvaluequery.md) implementation to find matching video content in your app’s media catalog.

## Topics

### Describing video search results
- [init(criteria: VideoSearch.Criteria)](./videosearch/init%28criteria%29.md)
  Creates a video search with a person’s search criteria.
- [var criteria: VideoSearch.Criteria](./videosearch/criteria-swift.property.md)
  The search criteria for the video request.
- [VideoSearch.Criteria](./videosearch/criteria-swift.enum.md)
  The metadata and classification of a person’s video search that the system provides.
### Type Aliases
- [VideoSearch.Specification](./videosearch/specification.md)
- [VideoSearch.UnwrappedType](./videosearch/unwrappedtype.md)
- [VideoSearch.ValueType](./videosearch/valuetype.md)
### Type Properties
- [static let defaultResolverSpecification: EmptyResolverSpecification<VideoSearch>](./videosearch/defaultresolverspecification.md)

## Relationships

### Conforms To
- [Copyable](../Swift/copyable.md)
- [CustomLocalizedStringResourceConvertible](../Foundation/customlocalizedstringresourceconvertible.md)
- [Decodable](../Swift/decodable.md)
- [DisplayRepresentable](../AppIntents/displayrepresentable.md)
- [Encodable](../Swift/encodable.md)
- [Equatable](../Swift/equatable.md)
- [Escapable](../Swift/escapable.md)
- [Hashable](../Swift/hashable.md)
- [InstanceDisplayRepresentable](../AppIntents/instancedisplayrepresentable.md)
- [IntentValueConvertible](../AppIntents/intentvalueconvertible.md)
- [IntentValueExpressing](../AppIntents/intentvalueexpressing.md)
- [PersistentlyIdentifiable](../AppIntents/persistentlyidentifiable.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)
- [TypeDisplayRepresentable](../AppIntents/typedisplayrepresentable.md)

## See Also

### Audio and video search results
- [Responding to media search and playback requests](./responding-to-media-search-and-playback-requests.md)
  Provide results for audio or video playback requests that people make by using Siri.
- [struct AudioSearch](./audiosearch.md)
  Results and metadata for a person’s audio search and playback request with Siri.


---

*[View on Apple Developer](https://developer.apple.com/documentation/mediaintents/videosearch)*
# Media Intents

**Framework**: Media Intents  
**Kind**: module  
**Role**: Framework

Enable people to use Siri to find and play media from your app.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+
- watchOS 27.0+

## Overview

People use Siri to find and play audio and media from your app. For example, someone can make specific requests like “Siri, play Example song by Example artist” or “Siri, play the latest episode from $podcast”. But, they also make vague requests, such as “Play the video my friend sent me” or “Play energetic music”. For every request, Siri needs to respond with a matching result from your app.

The Media Intents framework gives your app the [`AudioSearch`](./audiosearch.md) and [`VideoSearch`](./videosearch.md) types that the system needs to receive and resolve these requests, regardless of how the person phrases them. The system delivers the app search type to your app using the [App Intents](../AppIntents/AppIntents.md) framework, and you use App Intents to return matching results to Siri.

## Topics

### Audio and video search results
- [Responding to media search and playback requests](./responding-to-media-search-and-playback-requests.md)
  Provide results for audio or video playback requests that people make by using Siri.
- [struct AudioSearch](./audiosearch.md)
  Results and metadata for a person’s audio search and playback request with Siri.
- [struct VideoSearch](./videosearch.md)
  Results and metadata for a person’s video search and playback request with Siri.


---

*[View on Apple Developer](https://developer.apple.com/documentation/MediaIntents)*
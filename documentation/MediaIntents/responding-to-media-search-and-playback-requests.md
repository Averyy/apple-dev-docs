# Responding to media search and playback requests

**Framework**: Media Intents  
**Role**: Article

Provide results for audio or video playback requests that people make by using Siri.

## Overview

When someone uses Siri to search your app’s audio or video catalog, the system needs to query your app for matching content, present results, and allow the person to play content. To integrate your app with Apple Intelligence and Siri and provide this functionality, use the [App Intents](../AppIntents/AppIntents.md) framework. The Media Intents framework provides the [`AudioSearch`](./audiosearch.md) and [`VideoSearch`](./videosearch.md) types that you use when searching for matching content in your media catalog.

To respond to playback requests people make with Siri:

1. Create an *app entity* that describes your app’s content and conforms to the entity schemas in the [Audio](../AppIntents/app-schema-domain-audio.md) or [Video](../AppIntents/app-schema-domain-video.md) domains that App Intents provides. An app entity that conforms to a schema is a lightweight model object that contains the information needed to represent the data in Siri interactions.
2. Implement an [`IntentValueQuery`](../AppIntents/intentvaluequery.md) that finds matching results using the information that [`AudioSearch`](./audiosearch.md) or [`VideoSearch`](./videosearch.md) provides, and returns app entities that represent your playable content.
3. Create an app intent that conforms to the [`playAudio`](../AppIntents/appschema/audiointent/playaudio.md) or [`playContent`](../AppIntents/appschema/videointent/playcontent.md) schema and enables Siri to play the audio or video content.

## Create app entities

To return search results to the system, provide content in a format that Apple Intelligence and Siri understand by using the App Intents framework. To provide this format, describe audio or video content by creating an [`AppEntity`](../AppIntents/appentity.md) that conforms to the matching app entity schema. The [Video](../AppIntents/app-schema-domain-video.md) domain includes entity schemas that represent video content. The [Audio](../AppIntents/app-schema-domain-audio.md) domain includes entity schemas that represent audio content. For example, if you develop a music player with artists, albums, and songs, create entities that conform to the [`artist`](../AppIntents/appschema/audioentity/artist.md), [`album`](../AppIntents/appschema/audioentity/album.md), and [`song`](../AppIntents/appschema/audioentity/song.md) schemas.

The following code snippet shows an entity that conforms to the `.audio.song` schema:

```swift
@AppEntity(schema: .audio.song)
struct SongEntity {
    struct SongEntityQuery: EntityQuery {
        func entities(for identifiers: [SongEntity.ID]) async throws -> [SongEntity] {
            <#code#>
        }
    }
    static let defaultQuery = SongEntityQuery()

    var displayRepresentation: DisplayRepresentation {
        <#DisplayRepresentation#>
    }

    let id: <#Identifiable.ID#>
}
```

To learn more about App Intents and app intent schemas, see [Apple Intelligence and Siri AI](../AppIntents/apple-intelligence-and-siri-ai.md).

## Implement the intent value query

When you create an app entity, you include a default query implementation. In the `SongEntity` example, the `SongEntityQuery` structure conforms to [`EntityQuery`](../AppIntents/entityquery.md), the default protocol you use to provide app entities to the system. To let Siri respond to audio-search and playback requests, extend your entity query to conform to the [`IntentValueQuery`](../AppIntents/intentvaluequery.md) protocol:

```swift
extension SongEntityQuery: IntentValueQuery {
    func values(for audioSearch: AudioSearch) async throws -> [SongEntity] {
        let foundSongs: [SongEntity]
        
        // Use the audio search information
        // to find matching content.
        foundSongs = try await findMatchingSongs(audioSearch)
        
        return foundSongs
    }
}
```

To find matching video content, use the [`VideoSearch`](./videosearch.md) in your intent value query instead of `AudioSearch`.

## Find matching content

People ask Siri to find and play content in a variety of ways, from specific requests such as “Siri, play *song title* by *artist*” to open-ended asks like “Siri, play a beach video”. As a result, your app’s search logic is particularly important. Use the [`AudioSearch`](./audiosearch.md) or [`VideoSearch`](./videosearch.md) structure in the [`values(for:)`](../AppIntents/intentvaluequery/values%28for%29.md) callback to find matching content and return it as app entities.

The system classifies a person’s request and makes the classification available as the audio or video search’s criteria property. The following code snippet shows how you might provide recommended content if a person doesn’t include specific information in their request, for example, if a person requests “Play some music”.

```swift
func findMatchingSongs(_ audioSearch: AudioSearch) async throws -> [SongEntity] {
    switch audioSearch.criteria {
    case .searchQuery(let query):
        // Use the person's utterance to find results.
        // You can use different search strategies.
        return await processSearchQuery(query: query)
    case .unspecified:
        // The person didn't provide specific information; for example,
        // they might say "Play some music". Return relevant results based on
        // their favorites, recommended songs, and so on. 
        return await getRecommendedTracks()
    case .url(let urls):
        // The system was able to provide a URL to specific media.
        // Use it to return results from your catalog.
        return await resolveTracksFromURLs(urls)
    }
}
```

The [`AudioSearch`](./audiosearch.md) structure provides you with information based on the system’s understanding of a person’s request:

- **[`AudioSearch.Criteria.searchQuery(_:)`](./audiosearch/criteria-swift.enum/searchquery%28_%29.md)**: The system provides the person’s query, for example, “Example song by Example artist”.
- **[`AudioSearch.Criteria.url(_:)`](./audiosearch/criteria-swift.enum/url%28_%29.md)**: The system was able to identify a URL for the requested audio content. The source for the URL might be a URL that a person includes in their request, or onscreen content that an app made available to the system using the App Intents framework.
- **[`AudioSearch.Criteria.unspecified`](./audiosearch/criteria-swift.enum/unspecified.md)**: The person’s request doesn’t include specific information. Return relevant results based on their favorites, recommended songs, and so on.

If your app contains video content, finding matching content works almost identically to searching for audio content. Instead of `AudioSearch`, use [`VideoSearch`](./videosearch.md) and the information it provides using its [`VideoSearch.Criteria.searchQuery(_:)`](./videosearch/criteria-swift.enum/searchquery%28_%29.md), [`VideoSearch.Criteria.urls(_:)`](./videosearch/criteria-swift.enum/urls%28_%29.md), and [`VideoSearch.Criteria.unspecified`](./videosearch/criteria-swift.enum/unspecified.md) criteria.

## Create the app intent to play content

When someone chooses to perform an action for the returned audio or video results, the system performs your app’s logic for the chosen content. For example, if someone requests a specific song and your intent value query provides a result, the system needs a way to play the song in your app. The App Intents framework lets the system perform actions in your app if you implement an app intent that conforms to the schema for the requested action. For example, to allow the system to play a song, create an app intent that conforms to the [`playAudio`](../AppIntents/appschema/audiointent/playaudio.md) schema. For video content, use [`playContent`](../AppIntents/appschema/videointent/playcontent.md). For more information about implementing an app intent that conforms to an audio or video schema, see [Audio](../AppIntents/app-schema-domain-audio.md) and [Video](../AppIntents/app-schema-domain-video.md).

## See Also

### Audio and video search results
- [struct AudioSearch](./audiosearch.md)
  Results and metadata for a person’s audio search and playback request with Siri.
- [struct VideoSearch](./videosearch.md)
  Results and metadata for a person’s video search and playback request with Siri.


---

*[View on Apple Developer](https://developer.apple.com/documentation/mediaintents/responding-to-media-search-and-playback-requests)*
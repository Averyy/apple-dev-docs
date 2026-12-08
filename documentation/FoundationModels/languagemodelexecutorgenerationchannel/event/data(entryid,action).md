# data(entryID:action:)

**Framework**: Foundation Models  
**Kind**: method  
**Role**: Type Method

A data-entry event addressed to a transcript entry.

**Availability**:
- iOS 27.2+
- iPadOS 27.2+
- Mac Catalyst 27.2+
- macOS 27.2+
- tvOS 27.2+
- visionOS 27.2+
- watchOS 27.2+

## Declaration

```swift
static func data(entryID: String? = nil, action: LanguageModelExecutorGenerationChannel.DataEntry.Action) -> LanguageModelExecutorGenerationChannel.Event
```

## Discussion

The entry’s `contentType` (from [`update(contentType:content:metadata:)`](../dataentry/action-swift.struct/update%28contenttype,content,metadata%29.md)) is checked against [`supportsDataEntryType(_:)`](../../languagemodel/supportsdataentrytype%28_%29.md) before the entry is appended, and rejected entries surface as [`LanguageModelError.unsupportedTranscriptContent(_:)`](../../languagemodelerror/unsupportedtranscriptcontent%28_%29.md).

## Parameters

- `entryID`: The identifier for the data entry to upsert. Pass `nil` to have the framework assign a fresh id.
- `action`: The operation to perform on the data entry.

## See Also

### Handling the channel events
- [static func response(entryID: String?, action: LanguageModelExecutorGenerationChannel.Response.Action) -> LanguageModelExecutorGenerationChannel.Event](./response%28entryid,action%29.md)
  A response event addressed to a transcript entry.
- [static func toolCalls(entryID: String?, action: LanguageModelExecutorGenerationChannel.ToolCalls.Action) -> LanguageModelExecutorGenerationChannel.Event](./toolcalls%28entryid,action%29.md)
  A tool-calls event addressed to a transcript entry.
- [static func reasoning(entryID: String?, action: LanguageModelExecutorGenerationChannel.Reasoning.Action) -> LanguageModelExecutorGenerationChannel.Event](./reasoning%28entryid,action%29.md)
  A reasoning event addressed to a transcript entry.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/languagemodelexecutorgenerationchannel/event/data(entryid:action:))*
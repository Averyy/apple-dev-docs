# reasoning(entryID:action:)

**Framework**: Foundation Models  
**Kind**: method  
**Role**: Type Method

A reasoning event addressed to a transcript entry.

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
static func reasoning(entryID: String? = nil, action: LanguageModelExecutorGenerationChannel.Reasoning.Action) -> LanguageModelExecutorGenerationChannel.Event
```

## Parameters

- `entryID`: The reasoning entry this event targets. Pass `nil` to coalesce consecutive reasoning deltas into the trailing reasoning entry; pass an explicit id when you need a stable anchor.
- `action`: The operation to perform on the reasoning entry.

## See Also

### Handling the channel events
- [static func response(entryID: String?, action: LanguageModelExecutorGenerationChannel.Response.Action) -> LanguageModelExecutorGenerationChannel.Event](./response%28entryid,action%29.md)
  A response event addressed to a transcript entry.
- [static func toolCalls(entryID: String?, action: LanguageModelExecutorGenerationChannel.ToolCalls.Action) -> LanguageModelExecutorGenerationChannel.Event](./toolcalls%28entryid,action%29.md)
  A tool-calls event addressed to a transcript entry.
- [static func data(entryID: String?, action: LanguageModelExecutorGenerationChannel.DataEntry.Action) -> LanguageModelExecutorGenerationChannel.Event](./data%28entryid,action%29.md)
  A data-entry event addressed to a transcript entry.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/languagemodelexecutorgenerationchannel/event/reasoning(entryid:action:))*
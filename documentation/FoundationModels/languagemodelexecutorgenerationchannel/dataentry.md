# LanguageModelExecutorGenerationChannel.DataEntry

**Framework**: Foundation Models  
**Kind**: struct  
**Role**: Structure

A top-level data-entry event addressed to a transcript entry.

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
struct DataEntry
```

## Overview

A [`LanguageModelExecutorGenerationChannel.DataEntry`](./dataentry.md) event carries an entry-level action; the currently defined action is [`update(contentType:content:metadata:)`](./dataentry/action-swift.struct/update%28contenttype,content,metadata%29.md), which upserts a data entry with the given fields — replacing the existing entry that matches `entryID`, or appending a new one.

## Topics

### Structures
- [LanguageModelExecutorGenerationChannel.DataEntry.Action](./dataentry/action-swift.struct.md)
  An operation that can be performed on a data entry.
- [LanguageModelExecutorGenerationChannel.DataEntry.Update](./dataentry/update.md)
  The content carried by an [`update(contentType:content:metadata:)`](./dataentry/action-swift.struct/update%28contenttype,content,metadata%29.md) action.
### Instance Properties
- [var action: LanguageModelExecutorGenerationChannel.DataEntry.Action](./dataentry/action-swift.property.md)
  The action to perform.
- [var entryID: String?](./dataentry/entryid.md)
  The identifier for the entry.

## Relationships

### Conforms To
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)

## See Also

### Accessing the event types
- [LanguageModelExecutorGenerationChannel.Metadata](./metadata.md)
  Snapshot of an entry’s metadata dictionary.
- [LanguageModelExecutorGenerationChannel.Reasoning](./reasoning.md)
  A reasoning event.
- [LanguageModelExecutorGenerationChannel.ReasoningSignature](./reasoningsignature.md)
  Payload for a reasoning entry’s signature update.
- [LanguageModelExecutorGenerationChannel.TextFragment](./textfragment.md)
  Text appended to a streaming entry’s current text segment.
- [LanguageModelExecutorGenerationChannel.TextSegmentReplacement](./textsegmentreplacement.md)
  A replacement for a streaming entry’s current text segment.
- [LanguageModelExecutorGenerationChannel.Response](./response.md)
  A model-generated response event: text, segment replacements, citations, advisories, custom segments, metadata, or usage.
- [LanguageModelExecutorGenerationChannel.ToolCalls](./toolcalls.md)
  A tool-call lifecycle event, including per-call argument streaming, reasoning, metadata, usage, or retraction.
- [LanguageModelExecutorGenerationChannel.Usage](./usage.md)
  Snapshot of an entry’s token totals.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/languagemodelexecutorgenerationchannel/dataentry)*
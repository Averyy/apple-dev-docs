# DataEntryRepresentable

**Framework**: Foundation Models  
**Kind**: protocol  
**Role**: Protocol

A type that a model can produce and represent as a top-level transcript entry.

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
protocol DataEntryRepresentable : Sendable
```

## Overview

Conform to this protocol to describe how a value serializes into — and deserializes back from — a [`Transcript.DataEntry`](./transcript/dataentry.md).

[`transcriptRepresentation`](./dataentryrepresentable/transcriptrepresentation.md) is non-throwing: any fallible encoding should be surfaced from the conformer’s own initializer, where the developer is already deciding what input to accept. [`init(_:)`](./dataentryrepresentable/init%28_%29.md) is throwing because the wire representation may come from a persisted transcript, from over the network, or from any source the conformer doesn’t control, and could be malformed. The asymmetry mirrors Foundation’s `String.init(data:encoding:)` (failable) and `String.utf8` (total).

## Topics

### Initializers
- [init(Transcript.DataEntry) throws](./dataentryrepresentable/init%28_%29.md)
  Rehydrate this type from its transcript representation.
### Instance Properties
- [var transcriptRepresentation: Transcript.DataEntry](./dataentryrepresentable/transcriptrepresentation.md)
  How this type appears when recorded in a session transcript.

## Relationships

### Inherits From
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Custom language models
- [Running a Core AI model in a Foundation Models session](./running-a-core-ai-model-in-a-foundation-models-session.md)
  Send requests on device to an open source model you export with Core AI to get a consistent API experience.
- [protocol LanguageModel](./languagemodel.md)
  A protocol that you use to interface with a model.
- [struct LanguageModelCapabilities](./languagemodelcapabilities.md)
  A set of capabilities that a language model provides.
- [protocol DataAttachmentRepresentable](./dataattachmentrepresentable.md)
  A type that you use as the content of a data attachment.
- [protocol LanguageModelExecutor](./languagemodelexecutor.md)
  A protocol that defines the interface for responding to session requests.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/dataentryrepresentable)*
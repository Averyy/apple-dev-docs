# DataAttachmentRepresentable

**Framework**: Foundation Models  
**Kind**: protocol  
**Role**: Protocol

A type that you use as the content of a data attachment.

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
protocol DataAttachmentRepresentable : Sendable
```

## Overview

Conform to this protocol to describe how a value serializes into — and deserializes back from — a [`Transcript.DataAttachment`](./transcript/dataattachment.md). The serialized form is a portable [`Data`](../Foundation/data.md) blob identified by a content type identifier, which is what gets persisted when a [`Transcript`](./transcript.md) is encoded, so a transcript remains readable even in environments where the declaring package isn’t installed.

A [`LanguageModel`](./languagemodel.md) advertises which content types it accepts through [`supportsDataAttachmentType(_:)`](./languagemodel/supportsdataattachmenttype%28_%29.md); the framework validates each data attachment’s [`contentType`](./transcript/dataattachment/contenttype.md) against that predicate before dispatching to the executor.

## Topics

### Initializers
- [init(Transcript.DataAttachment) throws](./dataattachmentrepresentable/init%28_%29.md)
  Rehydrates this content from its transcript representation.
### Instance Properties
- [var transcriptRepresentation: Transcript.DataAttachment](./dataattachmentrepresentable/transcriptrepresentation.md)
  The transcript representation of this content.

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
- [protocol DataEntryRepresentable](./dataentryrepresentable.md)
  A type that a model can produce and represent as a top-level transcript entry.
- [protocol LanguageModelExecutor](./languagemodelexecutor.md)
  A protocol that defines the interface for responding to session requests.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/dataattachmentrepresentable)*
# SessionPropertyValues

**Framework**: Foundation Models  
**Kind**: class  
**Role**: Class

A container for property values.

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
final class SessionPropertyValues
```

## Mentions

- [Composing dynamic sessions with instructions and profiles](./composing-dynamic-sessions-with-instructions-and-profiles.md)

## Overview

Use session property values across your session. To help manage the context window, access [`history`](./sessionpropertyvalues/history.md) to modify the transcript for the session:

```swift
struct CompactingProfile: LanguageModelSession.DynamicProfile {
    @SessionProperty(\.history)
    var history

    var body: some LanguageModelSession.DynamicProfile {
        Profile {
            // Custom instructions and tools that you define.
        }
        .onResponse { _ in
            // Compact the history when the entries exceed a certain limit.
            if history.count > 100 {
                history = Array(history.suffix(50))
            }
        }
    }
}
```

Because updating the transcript history can cause cache invalidations for some models, carefully consider how you modify an existing transcript. For more information, see [Optimizing key-value caching in language model sessions](./optimizing-key-value-caching-in-language-model-sessions.md).

Use [`SessionPropertyEntry()`](./sessionpropertyentry%28%29.md) to create custom session properties.

## Topics

### Accessing the session history and instructions
- [var history: Transcript.HistoryView](./sessionpropertyvalues/history.md)
  The history portion of the session’s transcript.
### Accessing the subscript
- [subscript<K>(K.Type) -> K.Value](./sessionpropertyvalues/subscript%28_%29.md)
  Accesses the value stored for the given session property key.

## Relationships

### Conforms To
- [Copyable](../Swift/copyable.md)
- [Escapable](../Swift/escapable.md)
- [Observable](../Observation/observable.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Accessing session state
- [LanguageModelSession.SessionState](./languagemodelsession/sessionstate.md)
  A property wrapper type that stores session state.
- [LanguageModelSession.SessionProperty](./languagemodelsession/sessionproperty.md)
  A property wrapper that provides access to properties from within profiles, dynamic instructions, and tools.
- [LanguageModelSession.SessionBinding](./languagemodelsession/sessionbinding.md)
  A property wrapper type that provides a binding to session state from a parent scope.
- [protocol SessionPropertyKey](./sessionpropertykey.md)
  A protocol for defining a custom session property key.
- [macro SessionPropertyEntry()](./sessionpropertyentry%28%29.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/sessionpropertyvalues)*
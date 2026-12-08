# SessionPropertyEntry()

**Framework**: Foundation Models  
**Kind**: macro  
**Role**: Macro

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
@attached(accessor)
@attached(peer, names: prefixed(__Key_)) macro SessionPropertyEntry()
```

## Mentions

- [Composing dynamic sessions with instructions and profiles](./composing-dynamic-sessions-with-instructions-and-profiles.md)

## See Also

### Accessing session state
- [LanguageModelSession.SessionState](./languagemodelsession/sessionstate.md)
  A property wrapper type that stores session state.
- [LanguageModelSession.SessionProperty](./languagemodelsession/sessionproperty.md)
  A property wrapper that provides access to properties from within profiles, dynamic instructions, and tools.
- [LanguageModelSession.SessionBinding](./languagemodelsession/sessionbinding.md)
  A property wrapper type that provides a binding to session state from a parent scope.
- [class SessionPropertyValues](./sessionpropertyvalues.md)
  A container for property values.
- [protocol SessionPropertyKey](./sessionpropertykey.md)
  A protocol for defining a custom session property key.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/sessionpropertyentry())*
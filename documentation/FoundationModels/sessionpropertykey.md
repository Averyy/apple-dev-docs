# SessionPropertyKey

**Framework**: Foundation Models  
**Kind**: protocol  
**Role**: Protocol

A protocol for defining a custom session property key.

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
protocol SessionPropertyKey : SendableMetatype
```

## Topics

### Inspecting a property key
- [static var defaultValue: Self.Value](./sessionpropertykey/defaultvalue.md)
  The default value of the property key.
- [associatedtype Value](./sessionpropertykey/value.md)
  The type of value that represent this property key.

## Relationships

### Inherits From
- [SendableMetatype](../Swift/sendablemetatype.md)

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
- [macro SessionPropertyEntry()](./sessionpropertyentry%28%29.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/sessionpropertykey)*
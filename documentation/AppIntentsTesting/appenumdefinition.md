# AppEnumDefinition

**Framework**: App Intents Testing  
**Kind**: struct  
**Role**: Structure

An app enumeration definition for testing and dynamic enumeration creation.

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
struct AppEnumDefinition
```

## Mentions

- [Testing your App Intents code](./testing-your-app-intents-code.md)

## Overview

To create an app enum for testing, load the enum definition using [`IntentDefinitions`](./intentdefinitions.md) and its [`enums`](./intentdefinitions/enums.md) property. Then, set its value as shown in the following example:

```swift
let definitions = IntentDefinitions(
    bundleIdentifier: "com.apple.example"
)
let colorEnum = definitions.enums["Color"]
let redCase = colorEnum.makeCase("red") // Matches `Color.red`.
```

## Topics

### Creating an enumeration case
- [func makeCase(String) -> AnyAppEnum](./appenumdefinition/makecase%28_%29.md)
  Creates an enumeration case with the specified raw value.
### Identifying the enum
- [let typeIdentifier: String](./appenumdefinition/typeidentifier.md)
  The enum type’s unique identifier.
### Default Implementations
- [AppIntentTypeDefinition Implementations](./appenumdefinition/appintenttypedefinition-implementations.md)

## Relationships

### Conforms To
- [AppIntentTypeDefinition](./appintenttypedefinition.md)
- [Copyable](../Swift/copyable.md)
- [Decodable](../Swift/decodable.md)
- [Encodable](../Swift/encodable.md)
- [Equatable](../Swift/equatable.md)
- [Escapable](../Swift/escapable.md)
- [IntentValueExpectation](./intentvalueexpectation.md)
- [ResolvableIntentValueExpectation](./resolvableintentvalueexpectation.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Accessing app enums
- [var enums: IntentDefinitions.DefinitionCollection<AppEnumDefinition>](./intentdefinitions/enums.md)
  The definitions for the target app’s app enums.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appintentstesting/appenumdefinition)*
# AppEntityExpectationProviding

**Framework**: App Intents Testing  
**Kind**: protocol  
**Role**: Protocol

A value expectation that checks an app entity’s type and, optionally, its identifier or property values.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- tvOS 27.3+
- visionOS 27.3+
- watchOS 27.3+

## Declaration

```swift
protocol AppEntityExpectationProviding : IntentValueExpectation
```

## Overview

An entity definition on its own expects any entity of its type. Call [`expect`](./appentitydefinition/expect.md) to also check property values, or [`expectIdentifier(_:)`](./appentitydefinition/expectidentifier%28_%29.md) to expect a specific instance. Use entity expectations to check an intent result, a property that holds an entity, or an entity on its own with [`isSatisfied(by:)`](./intentvalueexpectation/issatisfied%28by%29.md).

You get entity expectations from entity definitions. Don’t declare new conformances to this protocol.

## Relationships

### Inherits From
- [IntentValueExpectation](./intentvalueexpectation.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)
### Inherited By
- [ResolvableAppEntityExpectation](./resolvableappentityexpectation.md)
### Conforming Types
- [AppEntityDefinition](./appentitydefinition.md)
- [AppEntityExpectation](./appentityexpectation.md)
- [AppEntityIdentifierExpectation](./appentityidentifierexpectation.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/appintentstesting/appentityexpectationproviding)*
# TransientAppEntityExpectationProviding

**Framework**: App Intents Testing  
**Kind**: protocol  
**Role**: Protocol

A value expectation that checks a transient app entity’s type and, optionally, its property values.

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
protocol TransientAppEntityExpectationProviding : IntentValueExpectation
```

## Overview

Create one by calling [`expect`](./transientappentitydefinition/expect.md), or use a [`TransientAppEntityDefinition`](./transientappentitydefinition.md) directly to check only the entity’s type. Don’t declare new conformances to this protocol.

## Relationships

### Inherits From
- [IntentValueExpectation](./intentvalueexpectation.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)
### Conforming Types
- [ResolvableTransientAppEntityExpectation](./resolvabletransientappentityexpectation.md)
- [TransientAppEntityDefinition](./transientappentitydefinition.md)
- [TransientAppEntityExpectation](./transientappentityexpectation.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/appintentstesting/transientappentityexpectationproviding)*
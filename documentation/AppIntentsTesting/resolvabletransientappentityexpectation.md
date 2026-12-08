# ResolvableTransientAppEntityExpectation

**Framework**: App Intents Testing  
**Kind**: struct  
**Role**: Structure

An expectation that checks a transient app entity’s type and property values as the caller passed them.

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
struct ResolvableTransientAppEntityExpectation
```

## Overview

You can pass it as an intent parameter expectation, as an intent result expectation, or wherever a property holds a transient entity.

You don’t create one directly. Call [`expect`](./transientappentitydefinition/expect.md) with property expectations that all conform to [`ResolvableIntentValueExpectation`](./resolvableintentvalueexpectation.md). To check a property with an [`AppEntityExpectation`](./appentityexpectation.md), see [`TransientAppEntityExpectation`](./transientappentityexpectation.md).

## Relationships

### Conforms To
- [IntentValueExpectation](./intentvalueexpectation.md)
- [ResolvableIntentValueExpectation](./resolvableintentvalueexpectation.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)
- [TransientAppEntityExpectationProviding](./transientappentityexpectationproviding.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/appintentstesting/resolvabletransientappentityexpectation)*
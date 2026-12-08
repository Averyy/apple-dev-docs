# TransientAppEntityExpectation

**Framework**: App Intents Testing  
**Kind**: struct  
**Role**: Structure

An expectation that checks a transient app entity’s type and property values, including properties that hold an entity checked by an [`AppEntityExpectation`](./appentityexpectation.md).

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
struct TransientAppEntityExpectation
```

## Overview

You don’t create one directly. [`expect`](./transientappentitydefinition/expect.md) returns this type when any property expectation isn’t a [`ResolvableIntentValueExpectation`](./resolvableintentvalueexpectation.md). Pass it to an intent’s result expectation or wherever a property holds a transient entity. An intent parameter doesn’t accept it.

## Relationships

### Conforms To
- [IntentValueExpectation](./intentvalueexpectation.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)
- [TransientAppEntityExpectationProviding](./transientappentityexpectationproviding.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/appintentstesting/transientappentityexpectation)*
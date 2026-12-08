# TransientAppEntityExpectationCallable

**Framework**: App Intents Testing  
**Kind**: struct  
**Role**: Structure

A value that you call with labeled property expectations to create a transient app entity expectation.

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
@dynamicCallable
struct TransientAppEntityExpectationCallable
```

## Overview

Get one from [`expect`](./transientappentitydefinition/expect.md) and call it like a method. The call returns a [`ResolvableTransientAppEntityExpectation`](./resolvabletransientappentityexpectation.md) when every argument conforms to [`ResolvableIntentValueExpectation`](./resolvableintentvalueexpectation.md), and a [`TransientAppEntityExpectation`](./transientappentityexpectation.md) otherwise.

## Topics

### Instance Methods
- [func dynamicallyCall(withKeywordArguments: KeyValuePairs<String, (any ResolvableIntentValueExpectation)?>) -> ResolvableTransientAppEntityExpectation](./transientappentityexpectationcallable/dynamicallycall%28withkeywordarguments%29-76dd7.md)
  Creates an expectation from property expectations that you label with property names.
- [func dynamicallyCall(withKeywordArguments: KeyValuePairs<String, (any IntentValueExpectation)?>) -> TransientAppEntityExpectation](./transientappentityexpectationcallable/dynamicallycall%28withkeywordarguments%29-78p7c.md)
  Creates an expectation when at least one argument isn’t a [`ResolvableIntentValueExpectation`](./resolvableintentvalueexpectation.md).

## Relationships

### Conforms To
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/appintentstesting/transientappentityexpectationcallable)*
# dynamicallyCall(withKeywordArguments:)

**Framework**: App Intents Testing  
**Kind**: method  
**Role**: Instance Method

Creates an expectation when at least one argument isn’t a [`ResolvableIntentValueExpectation`](../resolvableintentvalueexpectation.md).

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
func dynamicallyCall(withKeywordArguments args: KeyValuePairs<String, (any IntentValueExpectation)?>) -> TransientAppEntityExpectation
```

## Return Value

An expectation that checks each labeled property.

## Discussion

You don’t call this method directly. Swift calls it when you pass a property expectation that isn’t resolvable, such as an [`AppEntityExpectation`](../appentityexpectation.md). Give every argument a label, and use each label only once; otherwise, the method stops with a precondition failure. An intent parameter doesn’t accept the returned expectation.

## Parameters

- `args`: The property expectations, keyed by argument label. A `nil` value leaves the property unchecked.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appintentstesting/transientappentityexpectationcallable/dynamicallycall(withkeywordarguments:)-78p7c)*
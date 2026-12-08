# result(_:)

**Framework**: App Intents Testing  
**Kind**: method  
**Role**: Instance Method

Returns an intent expectation that also requires the intent’s result to satisfy the value expectation you specify.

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
func result(_ resultExpectation: (any IntentValueExpectation)?) -> AppIntentExpectation
```

## Return Value

An intent expectation that checks the same parameters and uses `resultExpectation` for the result, replacing any earlier result expectation.

## Discussion

Call this method after [`expect`](../appintentdefinition/expect.md) to check an intent’s parameters and its result together:

```swift
let expectation = createEventIntentDefinition
    .expect(title: .contains("NASA"))
    .result(eventEntityDefinition)
```

## Parameters

- `resultExpectation`: The value expectation for the intent’s result. Pass [`isNil`](../intentvalueexpectation/isnil.md) to expect no result, or `nil` to leave the result unchecked.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appintentstesting/appintentexpectation/result(_:))*
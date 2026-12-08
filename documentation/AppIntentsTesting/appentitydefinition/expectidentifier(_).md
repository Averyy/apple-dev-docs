# expectIdentifier(_:)

**Framework**: App Intents Testing  
**Kind**: method  
**Role**: Instance Method

Creates an expectation that an app entity is the instance with the specified identifier.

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
func expectIdentifier(_ identifier: String) -> AppEntityIdentifierExpectation
```

## Return Value

An expectation that compares an entity’s identifier to `identifier`.

## Discussion

Use the returned expectation for an intent parameter, an intent result, or a property that holds an entity. Call [`expect`](../appentityidentifierexpectation/expect.md) on it to also check the instance’s properties. For example:

```swift
let workCalendarExpectation = createEventIntentDefinition.expect(
    calendar: calendarEntityDefinition.expectIdentifier(
        "edea53fb-90b7-4481-afc7-d86e2dd0d27d"
    )
)
```

## Parameters

- `identifier`: The identifier of the entity instance to expect.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appintentstesting/appentitydefinition/expectidentifier(_:))*
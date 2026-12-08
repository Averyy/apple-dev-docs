# PrimitiveExpectation

**Framework**: App Intents Testing  
**Kind**: struct  
**Role**: Structure

A value expectation that checks whether a value is present or whether its string content matches.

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
struct PrimitiveExpectation
```

## Overview

Use a primitive expectation to require that an intent parameter, app entity property, or intent result has a value or has no value, or to check the content of a string value. String comparisons are exact and case-sensitive. A string expectation on a non-string value isn’t satisfied.

You don’t create a primitive expectation directly. Use [`isNil`](./intentvalueexpectation/isnil.md), [`notNil`](./intentvalueexpectation/notnil.md), [`contains(_:)`](./intentvalueexpectation/contains%28_%29.md), [`contains(regex:)`](./intentvalueexpectation/contains%28regex%29.md), or [`equals(_:)`](./intentvalueexpectation/equals%28_%29.md) instead. Passing `nil` as an `expect` argument is the same as leaving out its label: the expectation doesn’t check the value.

The following example expects an event with a title that contains “NASA”, a location, and no end date:

```swift
let createEventIntentDefinition = definitions.intents["CreateEventIntent"]
let expectation = createEventIntentDefinition.expect(
    title: .contains("NASA"),
    location: .notNil,
    endDate: .isNil
)
```

## Relationships

### Conforms To
- [IntentValueExpectation](./intentvalueexpectation.md)
- [ResolvableIntentValueExpectation](./resolvableintentvalueexpectation.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/appintentstesting/primitiveexpectation)*
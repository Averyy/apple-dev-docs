# isNil

**Framework**: App Intents Testing  
**Kind**: property  
**Role**: Type Property

An expectation that requires a parameter, property, or result to have no value.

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
static var isNil: PrimitiveExpectation { get }
```

Available when `Self` is `PrimitiveExpectation`.

## Discussion

Use this expectation to check that a value is absent. To leave a value unchecked, pass `nil` or leave out its label instead.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appintentstesting/intentvalueexpectation/isnil)*
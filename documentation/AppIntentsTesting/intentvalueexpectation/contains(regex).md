# contains(regex:)

**Framework**: App Intents Testing  
**Kind**: method  
**Role**: Type Method

Creates an expectation that requires the value to be a string that contains a match for a regular expression.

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
static func contains(regex: String) -> Self
```

Available when `Self` is `PrimitiveExpectation`.

## Return Value

An expectation that searches a string value for a match for `regex`.

## Discussion

The regular expression can match anywhere in the string, so `.contains(regex: "Building")` also matches “Old Building 4”. To match the whole string, anchor the regular expression with `^` and `$`. A value that isn’t a string doesn’t satisfy the expectation.

## Parameters

- `regex`: The regular expression to search for in the string.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appintentstesting/intentvalueexpectation/contains(regex:))*
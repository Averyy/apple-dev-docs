# expect

**Framework**: App Intents Testing  
**Kind**: property  
**Role**: Instance Property

A callable that creates a transient app entity expectation from labeled property expectations.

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
var expect: TransientAppEntityExpectationCallable { get }
```

## Discussion

Call `expect` with a labeled argument for each property you want to check. Omit a property or pass `nil` to leave it unchecked, and pass [`isNil`](../intentvalueexpectation/isnil.md) to expect it to be absent.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appintentstesting/transientappentitydefinition/expect)*
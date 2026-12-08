# MTRError.Code.invalidMessageLength

**Framework**: Matter  
**Kind**: case  
**Role**: Case

MTRErrorCodeGeneralError represents a generic Matter error with no further categorization.

**Availability**:
- iOS 16.1+
- iPadOS 16.1+
- Mac Catalyst 16.1+
- macOS 13.0+
- tvOS 16.1+
- visionOS 1.0+
- watchOS 9.1+

## Declaration

```swift
case invalidMessageLength
```

```c
MTRErrorCodeInvalidMessageLength
```

## Discussion

The userInfo will have a key named @“errorCode” whose value will be an integer representing the underlying Matter error code.  These integer values should not be assumed to be stable across releases, but may be useful in logging and debugging.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrerror/code/invalidmessagelength)*
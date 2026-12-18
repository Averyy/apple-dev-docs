# contains(_:)

**Framework**: UIKit  
**Kind**: method  
**Role**: Instance Method

Returns a Boolean value that indicates whether the focus environment contains the specified environment.

**Availability**:
- iOS 11.0+
- iPadOS 11.0+
- Mac Catalyst 11.0+
- tvOS 11.0+
- visionOS 1.0+

## Declaration

```swift
@MainActor
@preconcurrency func contains(_ environment: any UIFocusEnvironment) -> Bool
```

## Return Value

[`true`](../../Swift/true.md) if `environment` is contained by the current focus environment or [`false`](../../Swift/false.md) if it is not.

## Parameters

- `environment`: The focus environment to check.

## See Also

### Checking the ancestry of the environment
- [func contains(any UIFocusEnvironment) -> Bool](./contains%28_%29-4budh.md)
  Returns a Boolean value that indicates whether the focus environment contains the specified environment.
- [var parentFocusEnvironment: (any UIFocusEnvironment)?](./parentfocusenvironment.md)
  The parent focus environment for this environment.
- [var focusItemContainer: (any UIFocusItemContainer)?](./focusitemcontainer.md)
  The container for the child focus items in this focus environment.


---

*[View on Apple Developer](https://developer.apple.com/documentation/uikit/uifocusenvironment/contains(_:)-8yqav)*
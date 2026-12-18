# parentFocusEnvironment

**Framework**: UIKit  
**Kind**: property  
**Role**: Instance Property  
**Required**: Yes

The parent focus environment for this environment.

**Availability**:
- iOS 12.0+
- iPadOS 12.0+
- Mac Catalyst 13.1+
- tvOS 12.0+
- visionOS 1.0+

## Declaration

```swift
weak var parentFocusEnvironment: (any UIFocusEnvironment)? { get }
```

```objc
@property (nonatomic, weak, readonly, nullable) id<UIFocusEnvironment> parentFocusEnvironment;
```

## Discussion

The value of this property is `nil` when no parent container exists.

## See Also

### Checking the ancestry of the environment
- [func contains(any UIFocusEnvironment) -> Bool](./contains%28_%29-4budh.md)
  Returns a Boolean value that indicates whether the focus environment contains the specified environment.
- [func contains(any UIFocusEnvironment) -> Bool](./contains%28_%29-8yqav.md)
  Returns a Boolean value that indicates whether the focus environment contains the specified environment.
- [var focusItemContainer: (any UIFocusItemContainer)?](./focusitemcontainer.md)
  The container for the child focus items in this focus environment.


---

*[View on Apple Developer](https://developer.apple.com/documentation/uikit/uifocusenvironment/parentfocusenvironment)*
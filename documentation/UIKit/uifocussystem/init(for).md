# init(for:)

**Framework**: UIKit  
**Kind**: init  
**Role**: Initializer

Retrieves a focus system object that contains the state information for the specified object.

**Availability**:
- iOS 12.0+ - Deprecated in 15.0
- iPadOS 12.0+ - Deprecated in 15.0
- Mac Catalyst 13.1+ - Deprecated in 15.0
- tvOS 12.0+ - Deprecated in 15.0
- visionOS 1.0+ - Deprecated in 1.0

> **Deprecated**: Use [`focusSystem(for:)`](./focussystem%28for%29-5htbd.md) instead.

## Declaration

```swift
init?(for environment: any UIFocusEnvironment)
```

```objc
+ (UIFocusSystem *) focusSystemForEnvironment:(id<UIFocusEnvironment>) environment;
```

## Return Value

The [`UIFocusSystem`](../uifocussystem.md) object that manages the state for the specified object or `nil` if focus interactions are not available for the object.

## Parameters

- `environment`: The object whose state you want to return. Specify the view, view controller, or window whose state you want. You can also specify any other object that adopts the [`UIFocusEnvironment`](../uifocusenvironment.md) protocol.

## See Also

### Getting a focus system object
- [class func focusSystem(for: any UIFocusEnvironment) -> UIFocusSystem?](./focussystem%28for%29-5htbd.md)
  Retrieves the focus system for the specified environment.
- [class func focusSystem(for: any UIFocusEnvironment) -> UIFocusSystem?](./focussystem%28for%29-7tm2f.md)
  Retrieves the focus system for the specified environment.


---

*[View on Apple Developer](https://developer.apple.com/documentation/uikit/uifocussystem/init(for:))*
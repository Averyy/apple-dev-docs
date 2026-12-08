# ToolbarContainerBehavior

**Framework**: SwiftUI  
**Kind**: struct  
**Role**: Structure

Whether a container acts as a toolbar container, reading the toolbar content of its child views and placing that content into its own bar.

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
struct ToolbarContainerBehavior
```

## Overview

For example, if your app has a split view where the detail column has multiple child `NavigationStack`s, set the `toolbarContainerBehavior` to `.local` on each stack so that each one renders its own toolbar, instead of their toolbar content being rendered in a single toolbar managed by the split view.

## Topics

### Type Properties
- [static let automatic: ToolbarContainerBehavior](./toolbarcontainerbehavior/automatic.md)
  The system decides whether this container renders the toolbar, or whether its toolbar content integrates into a parent container’s bar.
- [static let local: ToolbarContainerBehavior](./toolbarcontainerbehavior/local.md)
  This container reads the toolbar content of its child views and always renders the content as a distinct bar in this container.

## Relationships

### Conforms To
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Configuring toolbar container behavior
- [func toolbarContainerBehavior(ToolbarContainerBehavior) -> some View](./view/toolbarcontainerbehavior%28_%29.md)
  Whether the container this modifier is applied to acts as a toolbar container, reading the toolbar content of its child views and placing that content into its own bar.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swiftui/toolbarcontainerbehavior)*
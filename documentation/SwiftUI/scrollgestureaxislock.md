# ScrollGestureAxisLock

**Framework**: SwiftUI  
**Kind**: struct  
**Role**: Structure

Controls whether a scrollable view locks scroll gestures to one axis during scrolling.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- visionOS 27.3+
- watchOS 27.3+

## Declaration

```swift
struct ScrollGestureAxisLock
```

## Overview

When a scrollable view scrolls along both axes, the system can lock each scroll gesture to its predominant axis, so that a mostly vertical gesture scrolls only vertically. Pass a value of this type to the [`scrollGestureAxisLock(_:)`](./view/scrollgestureaxislock%28_%29.md) modifier.

## Topics

### Type Properties
- [static var automatic: ScrollGestureAxisLock](./scrollgestureaxislock/automatic.md)
  Uses the platform’s default behavior for locking scroll gestures.
- [static var directional: ScrollGestureAxisLock](./scrollgestureaxislock/directional.md)
  Scroll gestures are locked to their predominant axis.
- [static var disabled: ScrollGestureAxisLock](./scrollgestureaxislock/disabled.md)
  Scroll gestures can move along both axes at once.

## Relationships

### Conforms To
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Scroll controls
- [func scrollPosition(Binding<ScrollPosition>, anchor: UnitPoint?) -> some View](./view/scrollposition%28_,anchor%29.md)
  Associates a binding to a scroll position with a scroll view within this view.
- [func scrollPosition(id: Binding<(some Hashable)?>, anchor: UnitPoint?) -> some View](./view/scrollposition%28id,anchor%29.md)
  Associates a binding to be updated when a scroll view within this view scrolls.
- [func defaultScrollAnchor(UnitPoint?) -> some View](./view/defaultscrollanchor%28_%29.md)
  Associates an anchor to control which part of the scroll view’s content should be rendered by default.
- [func defaultScrollAnchor(UnitPoint?, for: ScrollAnchorRole) -> some View](./view/defaultscrollanchor%28_,for%29.md)
  Associates an anchor to control the position of a scroll view in a particular circumstance.
- [func scrollTargetBehavior(some ScrollTargetBehavior) -> some View](./view/scrolltargetbehavior%28_%29.md)
  Sets the scroll behavior of views scrollable in the provided axes.
- [func scrollTargetLayout(isEnabled: Bool) -> some View](./view/scrolltargetlayout%28isenabled%29.md)
  Configures the outermost layout as a scroll target layout.
- [func scrollInputBehavior(ScrollInputBehavior, for: ScrollInputKind) -> some View](./view/scrollinputbehavior%28_,for%29.md)
  Enables or disables scrolling in scrollable views when using particular inputs.
- [func scrollTransition(ScrollTransitionConfiguration, axis: Axis?, transition: (EmptyVisualEffect, ScrollTransitionPhase) -> some VisualEffect) -> some View](./view/scrolltransition%28_,axis,transition%29.md)
  Applies the given transition, animating between the phases of the transition as this view appears and disappears within the visible region of the containing scroll view.
- [func scrollTransition(topLeading: ScrollTransitionConfiguration, bottomTrailing: ScrollTransitionConfiguration, axis: Axis?, transition: (EmptyVisualEffect, ScrollTransitionPhase) -> some VisualEffect) -> some View](./view/scrolltransition%28topleading,bottomtrailing,axis,transition%29.md)
  Applies the given transition, animating between the phases of the transition as this view appears and disappears within the visible region of the containing scroll view.
- [func onScrollGeometryChange<T>(for: T.Type, of: (ScrollGeometry) -> T, action: (T, T) -> Void) -> some View](./view/onscrollgeometrychange%28for,of,action%29.md)
  Adds an action to be performed when a value, created from a scroll geometry, changes.
- [func onScrollTargetVisibilityChange<ID>(idType: ID.Type, threshold: Double, ([ID]) -> Void) -> some View](./view/onscrolltargetvisibilitychange%28idtype,threshold,_%29.md)
  Adds an action to be called with information about what views would be considered visible.
- [func onScrollVisibilityChange(threshold: Double, (Bool) -> Void) -> some View](./view/onscrollvisibilitychange%28threshold,_%29.md)
  Adds an action to be called when the view crosses the threshold to be considered on/off screen.
- [func onScrollPhaseChange(_:)](./view/onscrollphasechange%28_%29.md)
  Adds an action to perform when the scroll phase of the first scroll view in the hierarchy changes.
- [func scrollGestureAxisLock(ScrollGestureAxisLock) -> some View](./view/scrollgestureaxislock%28_%29.md)
  Sets whether scrollable views within this view lock each scroll gesture to its predominant axis.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swiftui/scrollgestureaxislock)*
# scrollGestureAxisLock(_:)

**Framework**: SwiftUI  
**Kind**: method  
**Role**: Instance Method

Sets whether scrollable views within this view lock each scroll gesture to its predominant axis.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- visionOS 27.3+
- watchOS 27.3+

## Declaration

```swift
@MainActor
@preconcurrency func scrollGestureAxisLock(_ lock: ScrollGestureAxisLock) -> some View
```

## Return Value

A view that uses the specified locking behavior.

## Discussion

Use [`disabled`](../scrollgestureaxislock/disabled.md) so that people can pan diagonally across content like a canvas or a map. Use [`directional`](../scrollgestureaxislock/directional.md) to keep scrolling aligned vertically or horizontally, as in a spreadsheet.

For example, this scroll view lets people pan a floor plan freely in any direction:

```swift
ScrollView([.horizontal, .vertical]) {
    Image("FloorPlan")
}
.scrollGestureAxisLock(.disabled)
```

The locking behavior applies to the scroll views in this view hierarchy that are configured to scroll along both axes. Scroll views configured to scroll along a single axis, such as a [`List`](../list.md), ignore the locking behavior and pass it to the scroll views they contain. A scroll view configured to scroll along both axes doesn’t pass the locking behavior to nested child scroll views.

Pass [`automatic`](../scrollgestureaxislock/automatic.md) to use the platform’s default behavior.

## Parameters

- `lock`: The locking behavior to apply.

## See Also

### Scroll controls
- [func scrollPosition(Binding<ScrollPosition>, anchor: UnitPoint?) -> some View](./scrollposition%28_,anchor%29.md)
  Associates a binding to a scroll position with a scroll view within this view.
- [func scrollPosition(id: Binding<(some Hashable)?>, anchor: UnitPoint?) -> some View](./scrollposition%28id,anchor%29.md)
  Associates a binding to be updated when a scroll view within this view scrolls.
- [func defaultScrollAnchor(UnitPoint?) -> some View](./defaultscrollanchor%28_%29.md)
  Associates an anchor to control which part of the scroll view’s content should be rendered by default.
- [func defaultScrollAnchor(UnitPoint?, for: ScrollAnchorRole) -> some View](./defaultscrollanchor%28_,for%29.md)
  Associates an anchor to control the position of a scroll view in a particular circumstance.
- [func scrollTargetBehavior(some ScrollTargetBehavior) -> some View](./scrolltargetbehavior%28_%29.md)
  Sets the scroll behavior of views scrollable in the provided axes.
- [func scrollTargetLayout(isEnabled: Bool) -> some View](./scrolltargetlayout%28isenabled%29.md)
  Configures the outermost layout as a scroll target layout.
- [func scrollInputBehavior(ScrollInputBehavior, for: ScrollInputKind) -> some View](./scrollinputbehavior%28_,for%29.md)
  Enables or disables scrolling in scrollable views when using particular inputs.
- [func scrollTransition(ScrollTransitionConfiguration, axis: Axis?, transition: (EmptyVisualEffect, ScrollTransitionPhase) -> some VisualEffect) -> some View](./scrolltransition%28_,axis,transition%29.md)
  Applies the given transition, animating between the phases of the transition as this view appears and disappears within the visible region of the containing scroll view.
- [func scrollTransition(topLeading: ScrollTransitionConfiguration, bottomTrailing: ScrollTransitionConfiguration, axis: Axis?, transition: (EmptyVisualEffect, ScrollTransitionPhase) -> some VisualEffect) -> some View](./scrolltransition%28topleading,bottomtrailing,axis,transition%29.md)
  Applies the given transition, animating between the phases of the transition as this view appears and disappears within the visible region of the containing scroll view.
- [func onScrollGeometryChange<T>(for: T.Type, of: (ScrollGeometry) -> T, action: (T, T) -> Void) -> some View](./onscrollgeometrychange%28for,of,action%29.md)
  Adds an action to be performed when a value, created from a scroll geometry, changes.
- [func onScrollTargetVisibilityChange<ID>(idType: ID.Type, threshold: Double, ([ID]) -> Void) -> some View](./onscrolltargetvisibilitychange%28idtype,threshold,_%29.md)
  Adds an action to be called with information about what views would be considered visible.
- [func onScrollVisibilityChange(threshold: Double, (Bool) -> Void) -> some View](./onscrollvisibilitychange%28threshold,_%29.md)
  Adds an action to be called when the view crosses the threshold to be considered on/off screen.
- [func onScrollPhaseChange(_:)](./onscrollphasechange%28_%29.md)
  Adds an action to perform when the scroll phase of the first scroll view in the hierarchy changes.
- [struct ScrollGestureAxisLock](../scrollgestureaxislock.md)
  Controls whether a scrollable view locks scroll gestures to one axis during scrolling.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swiftui/view/scrollgestureaxislock(_:))*
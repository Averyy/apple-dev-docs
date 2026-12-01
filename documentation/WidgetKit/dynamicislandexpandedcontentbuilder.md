# DynamicIslandExpandedContentBuilder

**Framework**: WidgetKit  
**Kind**: struct  
**Role**: Structure

A result builder that constructs the content of an expanded Live Activity in the Dynamic Island.

**Availability**:
- iOS 16.1+
- iPadOS 16.1+
- Mac Catalyst 27.3+ (Beta)
- macOS 27.3+ (Beta)

## Declaration

```swift
@resultBuilder
struct DynamicIslandExpandedContentBuilder
```

## Topics

### Type Methods
- [static func buildPartialBlock<C0, C1>(accumulated: DynamicIslandExpandedContent<C0>, next: DynamicIslandExpandedContent<C1>) -> DynamicIslandExpandedContent<some View>
](./dynamicislandexpandedcontentbuilder/buildpartialblock%28accumulated,next%29-39sr0.md)
- [static func buildPartialBlock<C0, C1>(accumulated: DynamicIslandExpandedContent<C0>, next: DynamicIslandExpandedRegion<C1>) -> DynamicIslandExpandedContent<some View>
](./dynamicislandexpandedcontentbuilder/buildpartialblock%28accumulated,next%29-3jswv.md)
- [static func buildPartialBlock<C>(first: DynamicIslandExpandedRegion<C>) -> DynamicIslandExpandedContent<some View>
](./dynamicislandexpandedcontentbuilder/buildpartialblock%28first%29-5j108.md)
- [static func buildPartialBlock<C>(first: DynamicIslandExpandedContent<C>) -> DynamicIslandExpandedContent<some View>
](./dynamicislandexpandedcontentbuilder/buildpartialblock%28first%29-74hpw.md)

## See Also

### Creating the expanded presentation
- [init(DynamicIslandExpandedRegionPosition, priority: Double, content: () -> Content)](./dynamicislandexpandedregion/init%28_,priority,content%29.md)
  Creates the object that defines and positions the content of an expanded Live Activity in the Dynamic Island.
- [struct DynamicIslandExpandedRegionPosition](./dynamicislandexpandedregionposition.md)
  View positions of an expanded Live Activity that appears in the Dynamic Island.
- [func dynamicIsland(verticalPlacement: DynamicIslandExpandedRegionVerticalPlacement) -> some View\n](../SwiftUI/view/dynamicisland%28verticalplacement%29.md)
  Specifies the vertical placement for a view of an expanded Live Activity that appears in the Dynamic Island.
- [struct DynamicIslandExpandedRegionVerticalPlacement](./dynamicislandexpandedregionverticalplacement.md)
  Vertical view positions of an expanded Live Activity that appears in the Dynamic Island.
- [struct DynamicIslandExpandedContent](./dynamicislandexpandedcontent.md)
  A view that describes the expanded presentation of a Live Activity that appears in the Dynamic Island.


---

*[View on Apple Developer](https://developer.apple.com/documentation/widgetkit/dynamicislandexpandedcontentbuilder)*
# DynamicIslandExpandedRegionPosition

**Framework**: WidgetKit  
**Kind**: struct  
**Role**: Structure

View positions of an expanded Live Activity that appears in the Dynamic Island.

**Availability**:
- iOS 16.1+
- iPadOS 16.1+
- Mac Catalyst 27.3+ (Beta)
- macOS 27.3+ (Beta)

## Declaration

```swift
struct DynamicIslandExpandedRegionPosition
```

## Topics

### View positions
- [static let bottom: DynamicIslandExpandedRegionPosition](./dynamicislandexpandedregionposition/bottom.md)
  The bottom position in the Dynamic Island for views of an expanded Live Activity.
- [static let center: DynamicIslandExpandedRegionPosition](./dynamicislandexpandedregionposition/center.md)
  The center position in the Dynamic Island for views of an expanded Live Activity.
- [static let leading: DynamicIslandExpandedRegionPosition](./dynamicislandexpandedregionposition/leading.md)
  The leading position in the Dynamic Island for views of an expanded Live Activity.
- [static let trailing: DynamicIslandExpandedRegionPosition](./dynamicislandexpandedregionposition/trailing.md)
  The trailing position in the Dynamic Island for views of an expanded Live Activity.

## See Also

### Creating the expanded presentation
- [init(DynamicIslandExpandedRegionPosition, priority: Double, content: () -> Content)](./dynamicislandexpandedregion/init%28_,priority,content%29.md)
  Creates the object that defines and positions the content of an expanded Live Activity in the Dynamic Island.
- [func dynamicIsland(verticalPlacement: DynamicIslandExpandedRegionVerticalPlacement) -> some View\n](../SwiftUI/view/dynamicisland%28verticalplacement%29.md)
  Specifies the vertical placement for a view of an expanded Live Activity that appears in the Dynamic Island.
- [struct DynamicIslandExpandedRegionVerticalPlacement](./dynamicislandexpandedregionverticalplacement.md)
  Vertical view positions of an expanded Live Activity that appears in the Dynamic Island.
- [struct DynamicIslandExpandedContent](./dynamicislandexpandedcontent.md)
  A view that describes the expanded presentation of a Live Activity that appears in the Dynamic Island.
- [struct DynamicIslandExpandedContentBuilder](./dynamicislandexpandedcontentbuilder.md)
  A result builder that constructs the content of an expanded Live Activity in the Dynamic Island.


---

*[View on Apple Developer](https://developer.apple.com/documentation/widgetkit/dynamicislandexpandedregionposition)*
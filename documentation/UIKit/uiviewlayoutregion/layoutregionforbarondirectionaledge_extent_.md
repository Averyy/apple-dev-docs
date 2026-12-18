# layoutRegionForBarOnDirectionalEdge:extent:

**Framework**: UIKit  
**Kind**: method  
**Role**: Type Method

Returns a bar layout region of a given extent on a given directional edge.

**Availability**:
- iOS 27.1+
- iPadOS 27.1+
- Mac Catalyst 27.1+
- tvOS 27.1+
- visionOS 27.1+

## Declaration

```objc
+ (UIViewLayoutRegion *) layoutRegionForBarOnDirectionalEdge:(NSDirectionalRectEdge) edge extent:(CGFloat) extent;
```

## Discussion

> **Note**: Only a single edge is allowed per region.

## See Also

### Accessing insets and layout guides
- [UIViewLayoutRegion](../uiviewlayoutregion.md)
- [+ layoutRegionForBarOnEdge:extent:](./layoutregionforbaronedge_extent_.md)
  Returns a bar layout region of a given extent on a given edge.
- [UIViewLayoutRegionAdaptivityAxis](../uiviewlayoutregionadaptivityaxis.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/uikit/uiviewlayoutregion/layoutregionforbarondirectionaledge:extent:)*
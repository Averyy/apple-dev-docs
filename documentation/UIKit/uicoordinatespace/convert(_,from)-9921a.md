# convert(_:from:)

**Framework**: UIKit  
**Kind**: method  
**Role**: Instance Method  
**Required**: Yes

Converts a rectangle from the specified coordinate space to the coordinate space of the current object.

**Availability**:
- iOS 8.0+
- iPadOS 8.0+
- Mac Catalyst 13.1+
- tvOS
- visionOS 1.0+

## Declaration

```swift
func convert(_ rect: CGRect, from coordinateSpace: any UICoordinateSpace) -> CGRect
```

```objc
- (CGRect) convertRect:(CGRect) rect fromCoordinateSpace:(id<UICoordinateSpace>) coordinateSpace;
```

## Return Value

A rectangle specified in the coordinate space of the current object.

## Parameters

- `rect`: A rectangle in the specified coordinate space.
- `coordinateSpace`: The coordinate space in which `rect` is specified.

## See Also

### Converting between coordinate spaces
- [func convert(CGPoint, to: any UICoordinateSpace) -> CGPoint](./convert%28_,to%29-2ub7a.md)
  Converts a point from the coordinate space of the current object to the specified coordinate space.
- [func convert(CGPoint, from: any UICoordinateSpace) -> CGPoint](./convert%28_,from%29-3w27q.md)
  Converts a point from the specified coordinate space to the coordinate space of the current object.
- [func convert(CGRect, to: any UICoordinateSpace) -> CGRect](./convert%28_,to%29-3imkt.md)
  Converts a rectangle from the coordinate space of the current object to the specified coordinate space.


---

*[View on Apple Developer](https://developer.apple.com/documentation/uikit/uicoordinatespace/convert(_:from:)-9921a)*
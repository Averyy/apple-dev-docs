# radius

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The bounding sphere radius.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var radius: Float { get set }
```

## Discussion

Setting a smaller radius shrinks `halfExtents` to fit within the sphere when necessary.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/boundingspherebox/radius)*
# makeTextureResource(descriptor:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Creates a texture resource from the given descriptor.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final func makeTextureResource(descriptor: LowLevelTextureResource.Descriptor) throws -> LowLevelTextureResource
```

## Return Value

A newly created [`LowLevelTextureResource`](../lowleveltextureresource.md).

## Discussion

> **Throws**: An error if the descriptor is invalid or if the underlying GPU allocation fails.

## Parameters

- `descriptor`: The texture type, pixel format, dimensions, and usage flags.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrendercontextstandalone/maketextureresource(descriptor:))*
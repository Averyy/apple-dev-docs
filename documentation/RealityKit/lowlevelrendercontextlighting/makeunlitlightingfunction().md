# makeUnlitLightingFunction()

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method  
**Required**: Yes

Returns an unlit lighting function that emits the surface emissive color directly, without any lighting calculations.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
func makeUnlitLightingFunction() -> sending LowLevelMaterialResource.LightingFunction
```

## Return Value

An unlit [`LowLevelMaterialResource.LightingFunction`](../lowlevelmaterialresource/lightingfunction.md).

## See Also

### Making lighting functions
- [func makeImageBasedLightingFunction() -> sending LowLevelMaterialResource.LightingFunction](./makeimagebasedlightingfunction%28%29.md)
  Returns a lighting function using image-based lighting (IBL).


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrendercontextlighting/makeunlitlightingfunction())*
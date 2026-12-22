# init(color:intensity:attenuationRadius:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a point light component with a configuration.

**Availability**:
- iOS 13.0+
- iPadOS 13.0+
- Mac Catalyst 13.0+
- tvOS 26.0+
- visionOS 2.0+

## Declaration

```swift
init(color: PointLightComponent.Color = .white, intensity: Float = 26963.76, attenuationRadius: Float = 10.0)
```

**Other overloads**:

```swift
init(color: PointLightComponent.Color = .white, intensity: Float = 26963.76, attenuationRadius: Float = 10.0)
```

## Parameters

- `color`: The color of the light.
- `intensity`: The intensity of the light in lumens.
- `attenuationRadius`: The distance from the light source where its intensity reaches zero. Any objects at or beyond this distance do not receive illumination.

## See Also

### Creating a point light component
- [init(cgColor: CGColor, intensity: Float, attenuationRadius: Float)](./init%28cgcolor,intensity,attenuationradius%29.md)
  Creates a new instance with the specified color, intensity and attenuation.
- [init(color: PointLightComponent.Color, intensity: Float, attenuationRadius: Float)](./init%28color,intensity,attenuationradius%29-7y5wz.md)
  Creates a point light component with a configuration.
- [init(color: PointLightComponent.Color, intensity: Float, attenuationRadius: Float, attenuationFalloffExponent: Float)](./init%28color,intensity,attenuationradius,attenuationfalloffexponent%29-3f9x2.md)
  Creates a point light component with a configuration.
- [init(color: PointLightComponent.Color, intensity: Float, attenuationRadius: Float, attenuationFalloffExponent: Float)](./init%28color,intensity,attenuationradius,attenuationfalloffexponent%29-6pbxe.md)
  Creates a point light component with a configuration.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/pointlightcomponent/init(color:intensity:attenuationradius:)-3m3id)*
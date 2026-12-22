# SpotLightComponent

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

A component that defines a spotlight source.

**Availability**:
- iOS 13.0+
- iPadOS 13.0+
- Mac Catalyst 13.0+
- macOS 10.15+
- tvOS 26.0+
- visionOS 2.0+

## Declaration

```swift
struct SpotLightComponent
```

## Mentions

- [Automatically animating RealityKit entities](./automatically-animating-realitykit-entities.md)

## Overview

A spotlight illuminates a cone-shaped volume in the entity’s local forward direction along the z-axis’s negative direction, or `[0.0, 0.0, -1.0]`. Change the a spotlight’s direction with the `Entity/orientation` or [`look(at:from:upVector:relativeTo:)`](./hastransform/look%28at,from,upvector,relativeto%29.md) method, of the [`Entity`](./entity.md) with a spotlight component.

The light’s [`innerAngleInDegrees`](./spotlightcomponent/innerangleindegrees.md) and [`outerAngleInDegrees`](./spotlightcomponent/outerangleindegrees.md) reflect the size of the light’s cone relative to the entity’s forward direction. The light is at full intensity between `0` degrees and [`innerAngleInDegrees`](./spotlightcomponent/innerangleindegrees.md). RealityKit attenuates the light’s intensity between the inner angle and the outer angle. The spotlight’s intensity is `0.0` beyond the outer angle.

> 💡 **Tip**: Turn on shadows for a spotlight by adding the [`SpotLightComponent.Shadow`](./spotlightcomponent/shadow.md) component to an entity that has a `SpotLightComponent`.

The following table shows some real-world scenarios, to better explain how you can use [`intensity`](./spotlightcomponent/intensity.md) to control the brightness of the light in lumens, and [`attenuationRadius`](./spotlightcomponent/attenuationradius.md) to control how the level of brightness diminishes with distance from the light source:

| Scenario | Approximate Lumens | Attenuation Radius | Description |
| --- | --- | --- | --- |
| Small Accent Spotlight | 100-200 lumens | 5-10 meters | Highlights small objects or artwork |
| LED flashlight | 300-600 lumens | 50-70 meters | Beams a long distance illumination |
| Theatrical Spotlight | 500-1,000 lumens | 20-40 meters | Focuses attention to performers on a stage |
| Outdoor Security Spotlight | 1,000-2,000 lumens | 20-30 meters | Brightly illuminates specific outdoor areas |
| Film/TV Production Spotlight | 5,000-10,000 lumens | 50-100 meters | Provides focused, high-intensity lighting for sets |
| Large-Scale Event Spotlight | 50,000-100,000 lumens | 200-500 meters | Lights large outdoor events or concerts |

## Dynamic light capacity

On older hardware, only a limited number of dynamic lights can affect each object. Devices that support `MTLGPUFamily.apple6` or later lift this limit.

Excessive use of dynamic lights may contribute to user-noticeable frame drops and can cause the device to heat up in graphically demanding situations. Both the number of lights and each light’s coverage affect performance, so use properties like [`attenuationRadius`](./spotlightcomponent/attenuationradius.md) to keep a light’s influence no larger than your scene needs. Monitor the thermal state and reduce usage as a mitigation, if necessary.

Because this behavior varies by device, verify your scene’s lighting on the oldest hardware you support. You can check for this support at runtime with `MTLDevice.supportsFamily(.apple6)`.

## Topics

### Creating a spotlight
- [init(color: SpotLightComponent.Color, intensity: Float, innerAngleInDegrees: Float, outerAngleInDegrees: Float, attenuationRadius: Float)](./spotlightcomponent/init%28color,intensity,innerangleindegrees,outerangleindegrees,attenuationradius%29-5lat6.md)
  Creates a spotlight with the given parameters.
- [init(color: SpotLightComponent.Color, intensity: Float, innerAngleInDegrees: Float, outerAngleInDegrees: Float, attenuationRadius: Float)](./spotlightcomponent/init%28color,intensity,innerangleindegrees,outerangleindegrees,attenuationradius%29-6hhqb.md)
  Creates a spotlight with the given parameters.
- [init(color: SpotLightComponent.Color, intensity: Float, innerAngleInDegrees: Float, outerAngleInDegrees: Float, attenuationRadius: Float, attenuationFalloffExponent: Float)](./spotlightcomponent/init%28color,intensity,innerangleindegrees,outerangleindegrees,attenuationradius,attenuationfalloffexponent%29-9is8b.md)
  Creates a spotlight with the given parameters.
- [init(color: SpotLightComponent.Color, intensity: Float, innerAngleInDegrees: Float, outerAngleInDegrees: Float, attenuationRadius: Float, attenuationFalloffExponent: Float)](./spotlightcomponent/init%28color,intensity,innerangleindegrees,outerangleindegrees,attenuationradius,attenuationfalloffexponent%29-f6oe.md)
  Creates a spotlight with the given parameters.
### Configuring the spotlight
- [var intensity: Float](./spotlightcomponent/intensity.md)
  The intensity of the spotlight measured in lumen.
- [var innerAngleInDegrees: Float](./spotlightcomponent/innerangleindegrees.md)
  The inner angle of the spotlight in degrees.
- [var outerAngleInDegrees: Float](./spotlightcomponent/outerangleindegrees.md)
  The outer angle of the spotlight in degrees.
- [var attenuationRadius: Float](./spotlightcomponent/attenuationradius.md)
  The distance from the light source where its intensity reaches zero.
- [var attenuationFalloffExponent: Float](./spotlightcomponent/attenuationfalloffexponent.md)
  The exponent value for the light’s intensity falloff-transition curve.
### Setting the color
- [var color: SpotLightComponent.Color](./spotlightcomponent/color-2o8ve.md)
  A color for the spotlight.
- [var color: SpotLightComponent.Color](./spotlightcomponent/color-6enoj.md)
  A color for the spotlight.
### Supporting types
- [SpotLightComponent.Color](./spotlightcomponent/color-swift.typealias.md)
  A platform-specific type used to define color for a spotlight.
### Specifying the render layers
- [var layers: RenderLayer.Set](./spotlightcomponent/layers.md)
  The layers this light illuminates.
### Defining the light contribution
- [SpotLightComponent.SurroundingsLight](./spotlightcomponent/surroundingslight.md)
  A component that specifies that the spot light illuminates the physical and immersive environment.
- [SpotLightComponent.ProjectiveTexture](./spotlightcomponent/projectivetexture.md)
  A component that specifies a map of a projective texture or cookie light to use for shadow mapping.
### Structures
- [SpotLightComponent.Shadow](./spotlightcomponent/shadow.md)
  A spotlight component that adds shadows to entities that it illuminates.
### Initializers
- [init(color:intensity:innerAngleInDegrees:outerAngleInDegrees:attenuationRadius:)](./spotlightcomponent/init%28color,intensity,innerangleindegrees,outerangleindegrees,attenuationradius%29.md)
  Creates a spotlight with the given parameters.
- [init(color:intensity:innerAngleInDegrees:outerAngleInDegrees:attenuationRadius:attenuationFalloffExponent:)](./spotlightcomponent/init%28color,intensity,innerangleindegrees,outerangleindegrees,attenuationradius,attenuationfalloffexponent%29.md)
  Creates a spotlight with the given parameters.

## Relationships

### Conforms To
- [Component](./component.md)
- [Copyable](../Swift/copyable.md)
- [Equatable](../Swift/equatable.md)
- [Escapable](../Swift/escapable.md)

## See Also

### Spotlights and their shadows
- [SpotLightComponent.Shadow](./spotlightcomponent/shadow.md)
  A spotlight component that adds shadows to entities that it illuminates.
- [SpotLightComponent.Shadow.ShadowClippingPlane](./spotlightcomponent/shadow/shadowclippingplane.md)
  An object that specifies the mode of a shadow clipping plane.
- [SpotLightComponent.Shadow.ShadowMapCullMode](./spotlightcomponent/shadow/shadowmapcullmode.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/spotlightcomponent)*
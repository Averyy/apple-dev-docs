# BloomOptionsComponent

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

A component that sets the properties for the bloom post-processing effects.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
struct BloomOptionsComponent
```

## Overview

This component has no effect without a BloomComponent in your scene.

It’s best to maintain a single BloomOptionsComponent in your scene. If more than one BloomOptionsComponent exists in your scene, one will be chosen based on proximity to the camera and depth in the entity hierarchy.

## Topics

### Creating a bloom options component
- [init()](./bloomoptionscomponent/init%28%29.md)
  Creates a Bloom Options Component with default settings.
### Configuring the bloom effect
- [var strength: Float](./bloomoptionscomponent/strength.md)
  The intensity of the bloom effect.
- [var threshold: Float](./bloomoptionscomponent/threshold.md)
  The brightness threshold for bloom activation.
- [var blurRadius: Float](./bloomoptionscomponent/blurradius.md)
  The width of the bloom blur kernel as a percentage of viewport height

## Relationships

### Conforms To
- [Component](./component.md)
- [Copyable](../Swift/copyable.md)
- [Escapable](../Swift/escapable.md)

## See Also

### Bloom and tone mapping
- [struct BloomComponent](./bloomcomponent.md)
  The `BloomComponent` adds a luminous glow effect around bright objects in the scene by extracting and blurring the brightest parts of the image, then combining them back with the original rendering. If scope is set to `unbounded` Bloom will be computed on the entire screen. If scope is set to `hierarchical` multiple Bloom Components can be used to opt in only the regions around certain objects for blooming.
- [struct ToneMappingComponent](./tonemappingcomponent.md)
  A component that maps a scene’s brightness to display brightness using exposure and tone curve controls.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/bloomoptionscomponent)*
# generate(with:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Type Method

Creates an animation resource from a definition.

**Availability**:
- iOS 15.0+
- iPadOS 15.0+
- Mac Catalyst 15.0+
- macOS 12.0+
- tvOS 26.0+
- visionOS

## Declaration

```swift
@MainActor
@preconcurrency static func generate(with definition: any AnimationDefinition) throws -> AnimationResource
```

## Return Value

An animation resource that shares the configuration of the definition.

## Parameters

- `definition`: The configuration of a timeframe and visual semantics from which to generate an animation resource.

## See Also

### Creating an animation resource
- [static func sequence(with: [AnimationResource]) throws -> AnimationResource](./sequence%28with%29.md)
  Creates an animation resource that plays a collection of animations in a specified sequence.
- [static func group(with: [AnimationResource]) throws -> AnimationResource](./group%28with%29.md)
  Creates an animation resource that simultaneously plays back a collection of animations.
- [func `repeat`(count: Int) -> AnimationResource](./repeat%28count%29.md)
  Creates an animation that repeats the specified number of times.
- [func `repeat`(duration: TimeInterval) -> AnimationResource](./repeat%28duration%29.md)
  Repeats an animation for the specified amount of time.
- [static func makeActionAnimation<T>(for: T, duration: TimeInterval, name: String, bindTarget: BindTarget?, blendLayer: Int32, repeatMode: AnimationRepeatMode, fillMode: AnimationFillMode, trimStart: TimeInterval?, trimEnd: TimeInterval?, trimDuration: TimeInterval?, offset: TimeInterval, delay: TimeInterval, speed: Float) throws -> AnimationResource](./makeactionanimation%28for,duration,name,bindtarget,blendlayer,repeatmode,fillmode,trimstart,trimend,trimduration,offset,delay,speed%29.md)
  Creates an action animation containing a single event definition from an action.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/animationresource/generate(with:))*
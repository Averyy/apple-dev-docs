# parameterTypes

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property  
**Required**: Yes

The input types to user’s custom force computation.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+
- tvOS 26.0+
- visionOS 2.0+

## Declaration

```swift
var parameterTypes: PhysicsBodyParameterTypes { get }
```

## Default Implementations

### ForceEffectProtocol Implementations
- [var parameterTypes: PhysicsBodyParameterTypes](./parametertypes-whuc.md)
  Positions are returned by default to effect handlers.

## See Also

### Configuring the force effect
- [var forceMode: ForceMode](./forcemode.md)
  The mode that controls how the physics system interprets the outputs from a user’s custom force computation.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/forceeffectprotocol/parametertypes)*
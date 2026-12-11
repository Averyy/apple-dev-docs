# underlyingAccessory

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

A reference to the root accessory object.

**Availability**:
- visionOS 26.0+

## Declaration

```swift
var underlyingAccessory: Accessory? { get }
```

## Discussion

Provides access to the abstracted ARKit [`Accessory`](../../../ARKit/accessory.md) object.

## See Also

### Inspecting the accessory
- [var accessoryLocations: [AnchoringComponent.AccessoryLocation]](./accessorylocations.md)
  The list of anchor-able locations for this accessory.
- [func locationName(named: String) -> AnchoringComponent.AccessoryLocation?](./locationname%28named%29.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/anchoringcomponent/accessoryanchoringsource/underlyingaccessory)*
# init(device:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates the accessory anchoring source by the GCDevice asynchronously Returns an AccessoryAnchoringSource if the GCDevice supports spatial tracking, throwing an error otherwise

**Availability**:
- visionOS 26.0+

## Declaration

```swift
init(device: any GCDevice) async throws
```

## Parameters

- `device`: Device to track

## See Also

### Creating an anchoring source
- [init(type: AnchoringComponent.AccessoryAnchoringSource.AccessoryType, location: String?)](./init%28type,location%29.md)
  Creates an accessory anchoring source for a deferred accessory type.
- [init(accessory: Accessory) throws](./init%28accessory%29.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/anchoringcomponent/accessoryanchoringsource/init(device:))*
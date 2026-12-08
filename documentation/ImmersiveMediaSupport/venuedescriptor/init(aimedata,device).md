# init(aimeData:device:)

**Framework**: Immersive Media Support  
**Kind**: init  
**Role**: Initializer

Creates a venue descriptor instance from memory.

**Availability**:
- iOS 26.4+
- iPadOS 26.4+
- Mac Catalyst 26.4+
- macOS 26.0+
- visionOS 26.0+

## Declaration

```swift
init(aimeData: Data, device: (any MTLDevice)? = nil) async throws
```

## Parameters

- `aimeData`: The Data that contains the venue descriptor to parse.
- `device`: The Metal device to use when loading calibration meshes into memory.

## See Also

### Creating a venue descriptor
- [init(device: (any MTLDevice)?)](./init%28device%29.md)
  Creates an empty venue descriptor instance.
- [convenience init(aimeURL: URL, device: (any MTLDevice)?) async throws](./init%28aimeurl,device%29.md)
  Creates a venue descriptor instance from an AIME file.


---

*[View on Apple Developer](https://developer.apple.com/documentation/immersivemediasupport/venuedescriptor/init(aimedata:device:))*
# MTRDeviceControllerFactoryParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters, such as storage and an over-the-air (OTA) provider delegate, that configure a device controller factory when it starts.

**Availability**:
- iOS 16.4+
- iPadOS 16.4+
- Mac Catalyst 16.4+
- macOS 13.3+
- tvOS 16.4+
- visionOS 1.0+
- watchOS 9.4+

## Declaration

```swift
class MTRDeviceControllerFactoryParams
```

```objc
@interface MTRDeviceControllerFactoryParams : NSObject
```

## Mentions

- [Onboarding a Matter device](./onboarding-a-matter-device.md)

## Topics

### Initializers
- [init(storage: any MTRStorage)](./mtrdevicecontrollerfactoryparams/init%28storage%29.md)
### Instance Properties
- [var certificationDeclarationCertificates: [Data]?](./mtrdevicecontrollerfactoryparams/certificationdeclarationcertificates.md)
- [var otaProviderDelegate: (any MTROTAProviderDelegate)?](./mtrdevicecontrollerfactoryparams/otaproviderdelegate.md)
- [var port: NSNumber?](./mtrdevicecontrollerfactoryparams/port.md)
- [var productAttestationAuthorityCertificates: [Data]?](./mtrdevicecontrollerfactoryparams/productattestationauthoritycertificates.md)
- [var shouldStartServer: Bool](./mtrdevicecontrollerfactoryparams/shouldstartserver.md)
- [var storage: any MTRStorage](./mtrdevicecontrollerfactoryparams/storage.md)

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Inherited By
- [MTRControllerFactoryParams](./mtrcontrollerfactoryparams.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerfactoryparams)*
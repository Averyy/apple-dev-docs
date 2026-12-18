# MTRControllerFactoryParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters that configure the storage, certificates, and server behavior of a controller factory when it starts.

**Availability**:
- iOS 16.1+ - Deprecated in 16.4
- iPadOS 16.1+ - Deprecated in 16.4
- Mac Catalyst 16.1+ - Deprecated in 16.4
- macOS 13.0+ - Deprecated in 13.3
- tvOS 16.1+ - Deprecated in 16.4
- visionOS 1.0+ - Deprecated in 1.0
- watchOS 9.1+ - Deprecated in 9.4

> **Deprecated**: Please use MTRDeviceControllerFactoryParams

## Declaration

```swift
class MTRControllerFactoryParams
```

```objc
@interface MTRControllerFactoryParams : MTRDeviceControllerFactoryParams
```

## Topics

### Instance Properties
- [var cdCerts: [Data]?](./mtrcontrollerfactoryparams/cdcerts.md)
- [var paaCerts: [Data]?](./mtrcontrollerfactoryparams/paacerts.md)
- [var startServer: Bool](./mtrcontrollerfactoryparams/startserver.md)
- [var storageDelegate: any MTRPersistentStorageDelegate](./mtrcontrollerfactoryparams/storagedelegate.md)

## Relationships

### Inherits From
- [MTRDeviceControllerFactoryParams](./mtrdevicecontrollerfactoryparams.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcontrollerfactoryparams)*
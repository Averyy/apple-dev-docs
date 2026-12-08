# MTRDeviceControllerParameters

**Framework**: Matter  
**Kind**: class  
**Role**: Class

**Availability**:
- iOS 17.6+
- iPadOS 17.6+
- Mac Catalyst 17.6+
- macOS 14.6+
- tvOS 17.6+
- visionOS 1.0+
- watchOS 10.6+

## Declaration

```swift
class MTRDeviceControllerParameters
```

```objc
@interface MTRDeviceControllerParameters : MTRDeviceControllerAbstractParameters
```

## Topics

### Instance Properties
- [var certificationDeclarationCertificates: [Data]?](./mtrdevicecontrollerparameters/certificationdeclarationcertificates.md)
- [var concurrentSubscriptionEstablishmentsAllowedOnThread: Int](./mtrdevicecontrollerparameters/concurrentsubscriptionestablishmentsallowedonthread.md)
  Sets the maximum simultaneous subscription establishments that can be happening at one time for devices on Thread. This defaults to a large number.
- [var productAttestationAuthorityCertificates: [Data]?](./mtrdevicecontrollerparameters/productattestationauthoritycertificates.md)
- [var shouldAdvertiseOperational: Bool](./mtrdevicecontrollerparameters/shouldadvertiseoperational.md)
  Whether the controller should advertise its operational identity.  Defaults to NO.
- [var storageBehaviorConfiguration: MTRDeviceStorageBehaviorConfiguration?](./mtrdevicecontrollerparameters/storagebehaviorconfiguration.md)
  Sets the storage behavior configuration - see MTRDeviceStorageBehaviorConfiguration.h for details
### Instance Methods
- [func setOTAProviderDelegate(any MTROTAProviderDelegate, queue: dispatch_queue_t)](./mtrdevicecontrollerparameters/setotaproviderdelegate%28_,queue%29.md)
  Set an MTROTAProviderDelegate to call (on the provided queue).  Only needs to be called if this controller should be able to handle OTA for devices.
- [func setOperationalCertificateIssuer(any MTROperationalCertificateIssuer, queue: dispatch_queue_t)](./mtrdevicecontrollerparameters/setoperationalcertificateissuer%28_,queue%29.md)
  Set an MTROperationalCertificateIssuer to call (on the provided queue) when operational certificates need to be provided during commissioning.

## Relationships

### Inherits From
- [MTRDeviceControllerAbstractParameters](./mtrdevicecontrollerabstractparameters.md)
### Inherited By
- [MTRDeviceControllerExternalCertificateParameters](./mtrdevicecontrollerexternalcertificateparameters.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerparameters)*
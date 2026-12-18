# Controller initialization

**Framework**: Matter  
**Role**: API Collection

Initialize the object that controls Matter accessories.

## Overview

These methods enable the creation and initialization of a device controller ([`MTRDeviceController`](./mtrdevicecontroller.md)) on a specific Matter *fabric*. A fabric is a set of accessories and device controllers that can communicate with each other. You use the device controller to commission and control accessories.

## Topics

### Initialization
- [class MTRDeviceControllerFactory](./mtrdevicecontrollerfactory.md)
- [class MTRDeviceControllerFactoryParams](./mtrdevicecontrollerfactoryparams.md)
  The parameters, such as storage and an over-the-air (OTA) provider delegate, that configure a device controller factory when it starts.
- [protocol MTRStorage](./mtrstorage.md)
- [protocol MTROTAProviderDelegate](./mtrotaproviderdelegate.md)
- [class MTRFabricInfo](./mtrfabricinfo.md)
- [class MTRDeviceController](./mtrdevicecontroller.md)
- [class MTRDeviceControllerStartupParams](./mtrdevicecontrollerstartupparams.md)
  Parameters that start a device controller with either a certificate-signing keypair or an existing operational certificate chain.
- [protocol MTRKeypair](./mtrkeypair.md)
- [protocol MTROperationalCertificateIssuer](./mtroperationalcertificateissuer.md)
- [class MTRControllerFactory](./mtrcontrollerfactory.md)
- [class MTRControllerFactoryParams](./mtrcontrollerfactoryparams.md)
  The parameters that configure the storage, certificates, and server behavior of a controller factory when it starts.
- [protocol MTRPersistentStorageDelegate](./mtrpersistentstoragedelegate.md)
- [protocol MTRNOCChainIssuer](./mtrnocchainissuer.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/controller-initialization)*
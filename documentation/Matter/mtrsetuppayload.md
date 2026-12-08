# MTRSetupPayload

**Framework**: Matter  
**Kind**: class  
**Role**: Class

**Availability**:
- iOS 16.1+
- iPadOS 16.1+
- Mac Catalyst 16.1+
- macOS 13.0+
- tvOS 16.1+
- visionOS 1.0+
- watchOS 9.1+

## Declaration

```swift
class MTRSetupPayload
```

```objc
@interface MTRSetupPayload : NSObject
```

## Mentions

- [Onboarding a Matter device](./onboarding-a-matter-device.md)

## Topics

### Initializers
- [init(onboardingPayload: String) throws](./mtrsetuppayload/init%28onboardingpayload%29.md)
- [init?(payload: String)](./mtrsetuppayload/init%28payload%29.md)
  Initializes the payload object from the provide QR Code or Manual Pairing Code string. Returns nil if the payload is not valid.
- [init(setupPasscode: NSNumber, discriminator: NSNumber)](./mtrsetuppayload/init%28setuppasscode,discriminator%29.md)
  Initialize an MTRSetupPayload with the given passcode and discriminator. This will pre-set version, product id, and vendor id to 0.
- [init?(coder: NSCoder)](./mtrsetuppayload/init%28coder%29.md)
### Instance Properties
- [var commissioningFlow: MTRCommissioningFlow](./mtrsetuppayload/commissioningflow.md)
- [var discoveryCapabilities: MTRDiscoveryCapabilities](./mtrsetuppayload/discoverycapabilities.md)
- [var discriminator: NSNumber](./mtrsetuppayload/discriminator.md)
- [var hasShortDiscriminator: Bool](./mtrsetuppayload/hasshortdiscriminator.md)
- [var productID: NSNumber](./mtrsetuppayload/productid.md)
- [var rendezvousInformation: NSNumber?](./mtrsetuppayload/rendezvousinformation.md)
- [var serialNumber: String?](./mtrsetuppayload/serialnumber.md)
  The value of the Serial Number extension element, if any.
- [var setUpPINCode: NSNumber](./mtrsetuppayload/setuppincode.md)
- [var setupPasscode: NSNumber](./mtrsetuppayload/setuppasscode.md)
- [var vendorElements: [MTROptionalQRCodeInfo]](./mtrsetuppayload/vendorelements.md)
  The list of Manufacturer-specific extension elements contained in the setup code. May be empty.
- [var vendorID: NSNumber](./mtrsetuppayload/vendorid.md)
- [var version: NSNumber](./mtrsetuppayload/version.md)
- [var isConcatenated: Bool](./mtrsetuppayload/isconcatenated.md)
  Whether this object represents a concatenated QR Code payload consisting of two or more underlying payloads. If YES, then:
- [var subPayloads: [MTRSetupPayload]](./mtrsetuppayload/subpayloads.md)
  The individual constituent payloads, if the receiver represents a concatenated payload.
### Instance Methods
- [func addOrReplaceVendorElement(MTROptionalQRCodeInfo)](./mtrsetuppayload/addorreplacevendorelement%28_%29.md)
  Adds or replaces a Manufacturer-specific extension element.
- [func getAllOptionalVendorData() throws -> [MTROptionalQRCodeInfo]](./mtrsetuppayload/getalloptionalvendordata%28%29.md)
- [func manualEntryCode() -> String?](./mtrsetuppayload/manualentrycode%28%29.md)
  Creates a Manual Pairing Code from this setup payload. Returns nil if this payload cannot be represented as a valid Manual Pairing Code.
- [func qrCodeString() -> String?](./mtrsetuppayload/qrcodestring%28%29.md)
  Creates a QR Code payload from this setup payload. Returns nil if this payload cannot be represented as a valid QR Code.
- [func qrCodeString(NSErrorPointer) -> String?](./mtrsetuppayload/qrcodestring%28_%29.md)
- [func removeVendorElement(withTag: NSNumber)](./mtrsetuppayload/removevendorelement%28withtag%29.md)
  Removes the extension element with the specified tag, if any. The tag must be in the range 0x80 - 0xFF.
- [func vendorElement(withTag: NSNumber) -> MTROptionalQRCodeInfo?](./mtrsetuppayload/vendorelement%28withtag%29.md)
  Returns the Manufacturer-specific extension element with the specified tag, if any. The tag must be in the range 0x80 - 0xFF.
- [- init](./mtrsetuppayload/init.md)
### Type Methods
- [class func generateRandomPIN() -> Int](./mtrsetuppayload/generaterandompin%28%29.md)
  Generate a random Matter-valid setup PIN.
- [class func generateRandomSetupPasscode() -> NSNumber](./mtrsetuppayload/generaterandomsetuppasscode%28%29.md)
  Generate a random Matter-valid setup passcode.
- [class func new() -> Self](./mtrsetuppayload/new%28%29.md)
- [class func isValidSetupPasscode(NSNumber) -> Bool](./mtrsetuppayload/isvalidsetuppasscode%28_%29.md)
  Check whether the provided setup passcode (represented as an unsigned integer) is a valid setup passcode.

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [Copyable](../Swift/copyable.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Escapable](../Swift/escapable.md)
- [Hashable](../Swift/hashable.md)
- [NSCoding](../Foundation/nscoding.md)
- [NSCopying](../Foundation/nscopying.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)
- [NSSecureCoding](../Foundation/nssecurecoding.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrsetuppayload)*
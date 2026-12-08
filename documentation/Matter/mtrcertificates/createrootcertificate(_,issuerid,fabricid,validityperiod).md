# createRootCertificate(_:issuerID:fabricID:validityPeriod:)

**Framework**: Matter  
**Kind**: method  
**Role**: Type Method

Create a root (self-signed) X.509 DER encoded certificate that has the right fields to be a valid Matter root certificate.

**Availability**:
- iOS 16.6+
- iPadOS 16.6+
- Mac Catalyst 16.6+
- macOS 13.5+
- tvOS 16.6+
- visionOS 1.0+
- watchOS 9.6+

## Declaration

```swift
class func createRootCertificate(_ keypair: any MTRKeypair, issuerID: NSNumber?, fabricID: NSNumber?, validityPeriod: DateInterval) throws -> Data
```

```objc
+ (MTRCertificateDERBytes) createRootCertificate:(id<MTRKeypair>) keypair issuerID:(NSNumber *) issuerID fabricID:(NSNumber *) fabricID validityPeriod:(NSDateInterval *) validityPeriod error:(NSError **) error;
```

## Discussion

If issuerID is not nil, it’s unsignedLongLongValue will be used for the matter-rcac-id attribute in the subject distinguished name of the resulting certificate.

If issuerID is nil, a random value will be generated for matter-rcac-id.

If fabricID is not nil, it will be included in the subject DN of the certificate.  In this case it must be a valid Matter fabric id.

validityPeriod specifies when the certificate will be valid. Note that there is currently no mechanism available in Matter to update or rotate the root certificate of a fabric installed on a device. A certificate with no expiration time can be created by specifying [NSDate distantFuture] for the end of the period.

On failure returns nil and if “error” is not null sets *error to the relevant error.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcertificates/createrootcertificate(_:issuerid:fabricid:validityperiod:))*
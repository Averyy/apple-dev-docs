# createIntermediateCertificate(_:rootCertificate:intermediatePublicKey:issuerID:fabricID:validityPeriod:)

**Framework**: Matter  
**Kind**: method  
**Role**: Type Method

Create an intermediate X.509 DER encoded certificate that has the right fields to be a valid Matter intermediate certificate.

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
class func createIntermediateCertificate(_ rootKeypair: any MTRKeypair, rootCertificate: Data, intermediatePublicKey: SecKey, issuerID: NSNumber?, fabricID: NSNumber?, validityPeriod: DateInterval) throws -> Data
```

```objc
+ (MTRCertificateDERBytes) createIntermediateCertificate:(id<MTRKeypair>) rootKeypair rootCertificate:(MTRCertificateDERBytes) rootCertificate intermediatePublicKey:(SecKeyRef) intermediatePublicKey issuerID:(NSNumber *) issuerID fabricID:(NSNumber *) fabricID validityPeriod:(NSDateInterval *) validityPeriod error:(NSError **) error;
```

## Discussion

If issuerID is not nil, it’s unsignedLongLongValue will be used for the matter-icac-id attribute in the subject distinguished name of the resulting certificate.

If issuerID is nil, a random value will be generated for matter-icac-id.

If fabricID is not nil, it will be included in the subject DN of the certificate.  In this case it must be a valid Matter fabric id.

validityPeriod specifies when the certificate will be valid. A certificate with no expiration time can be created by specifying [NSDate distantFuture] for the end of the period.

On failure returns nil and if “error” is not null sets *error to the relevant error.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcertificates/createintermediatecertificate(_:rootcertificate:intermediatepublickey:issuerid:fabricid:validityperiod:))*
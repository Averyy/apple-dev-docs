# createOperationalCertificate(_:signingCertificate:operationalPublicKey:fabricID:nodeID:caseAuthenticatedTags:validityPeriod:)

**Framework**: Matter  
**Kind**: method  
**Role**: Type Method

Create an X.509 DER encoded certificate that has the right fields to be a valid Matter operational certificate.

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
class func createOperationalCertificate(_ signingKeypair: any MTRKeypair, signingCertificate: Data, operationalPublicKey: SecKey, fabricID: NSNumber, nodeID: NSNumber, caseAuthenticatedTags: Set<NSNumber>?, validityPeriod: DateInterval) throws -> Data
```

```objc
+ (MTRCertificateDERBytes) createOperationalCertificate:(id<MTRKeypair>) signingKeypair signingCertificate:(MTRCertificateDERBytes) signingCertificate operationalPublicKey:(SecKeyRef) operationalPublicKey fabricID:(NSNumber *) fabricID nodeID:(NSNumber *) nodeID caseAuthenticatedTags:(NSSet<NSNumber *> *) caseAuthenticatedTags validityPeriod:(NSDateInterval *) validityPeriod error:(NSError **) error;
```

## Discussion

signingKeypair and signingCertificate are the root or intermediate that is signing the operational certificate.

nodeID and fabricID are expected to be 64-bit unsigned integers.

nodeID must be a valid Matter operational node id.

fabricID must be a valid Matter fabric id.

caseAuthenticatedTags may be nil to indicate no CASE Authenticated Tags should be used.  If caseAuthenticatedTags is not nil, it must contain at most 3 numbers, which are expected to be 32-bit unsigned Case Authenticated Tag values.

validityPeriod specifies when the certificate will be valid. A certificate with no expiration time can be created by specifying [NSDate distantFuture] for the end of the period.

On failure returns nil and if “error” is not null sets *error to the relevant error.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcertificates/createoperationalcertificate(_:signingcertificate:operationalpublickey:fabricid:nodeid:caseauthenticatedtags:validityperiod:))*
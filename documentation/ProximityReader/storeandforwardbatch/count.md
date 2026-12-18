# count

**Framework**: Proximity Reader  
**Kind**: property  
**Role**: Instance Property

The number of payments this batch includes.

**Availability**:
- iOS 18.4+
- iPadOS 18.4+
- Mac Catalyst 18.4+

## Declaration

```swift
let count: Int
```

## See Also

### Getting the batch details
- [let id: String](./id.md)
  The unique identifier for the batch.
- [let intermediateCertificate: [String]](./intermediatecertificate.md)
  An array that contains the intermediate certificates that the system uses to sign the leaf certificate.
- [let leafCertificate: String](./leafcertificate.md)
  The leaf certificate the framework uses to sign this batch.
- [let payments: [StoreAndForwardBatch.StoredPaymentCardReadResult]](./payments.md)
  The payments that are part of the batch.
- [let signature: String](./signature.md)
  The signature, as a Base64-encoded string, that guarantees the integrity of the batch.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/storeandforwardbatch/count)*
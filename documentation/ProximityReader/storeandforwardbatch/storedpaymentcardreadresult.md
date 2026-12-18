# StoreAndForwardBatch.StoredPaymentCardReadResult

**Framework**: Proximity Reader  
**Kind**: struct  
**Role**: Structure

A result structure that represents each payment the framework read using a Store and Forward session.

**Availability**:
- iOS 18.4+
- iPadOS 18.4+
- Mac Catalyst 18.4+

## Declaration

```swift
struct StoredPaymentCardReadResult
```

## Topics

### Instance Properties
- [let generalCardData: String](./storedpaymentcardreadresult/generalcarddata.md)
  A Base64-encoded string that contains general cardholder and terminal data in tag-length-value (TLV) format.
- [let id: String](./storedpaymentcardreadresult/id.md)
  The unique identifier for the payment.
- [let paymentCardData: String](./storedpaymentcardreadresult/paymentcarddata.md)
  A Base64-encoded string that contains the encrypted payment information to send to your payment provider.
- [let signature: String](./storedpaymentcardreadresult/signature.md)
  The signature, as a Base64-encoded string, that guarantees the integrity of the payment

## Relationships

### Conforms To
- [Encodable](../../Swift/encodable.md)
- [Identifiable](../../Swift/identifiable.md)
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)

## See Also

### Accepting payments offline
- [func prepareStoreAndForward() async throws -> StoreAndForwardPaymentCardReaderSession](../paymentcardreader/preparestoreandforward%28%29.md)
  Configures the pipeline for reading payment or loyalty cards in Store and Forward mode.
- [class StoreAndForwardPaymentCardReaderSession](../storeandforwardpaymentcardreadersession.md)
  The object you use to start reading a contactless payment or loyalty card in Store and Forward mode.
- [struct PaymentCardReaderStore](../paymentcardreaderstore.md)
  A structure that manages the store that contains all the Store and Forward reads.
- [struct StoreAndForwardBatch](../storeandforwardbatch.md)
  A structure that stores the data to send to the payment service provider to process.
- [struct StoreAndForwardBatchDeletionToken](../storeandforwardbatchdeletiontoken.md)
  A secure token that you use to delete a Store and Forward batch.
- [struct StoreAndForwardStatus](../storeandforwardstatus.md)
  A structure that describes the Store and Forward session status.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/storeandforwardbatch/storedpaymentcardreadresult)*
# PaymentCardReaderStore

**Framework**: Proximity Reader  
**Kind**: struct  
**Role**: Structure

A structure that manages the store that contains all the Store and Forward reads.

**Availability**:
- iOS 18.4+
- iPadOS 18.4+
- Mac Catalyst 18.4+

## Declaration

```swift
struct PaymentCardReaderStore
```

## Topics

### Instance Methods
- [func fetchStoredPaymentCardReadResultBatch(size: Int) async throws -> StoreAndForwardBatch](./paymentcardreaderstore/fetchstoredpaymentcardreadresultbatch%28size%29.md)
  Returns a batch of reads the framework previously stored, in chronological order, of the size you request.
- [func fetchStoredPaymentCardReadResultCount() async throws -> Int](./paymentcardreaderstore/fetchstoredpaymentcardreadresultcount%28%29.md)
  Returns the number of reads the framework performed using a Store and Forward session.
- [func resetBatchState() async throws](./paymentcardreaderstore/resetbatchstate%28%29.md)
  Resets the current batch state in the store, allowing you to request a new batch.
- [func resolveBatch(batchDeletionToken: StoreAndForwardBatchDeletionToken) async throws -> Int](./paymentcardreaderstore/resolvebatch%28batchdeletiontoken%29.md)
  Deletes the current batch and all its Store and Forward payments, allowing you to request a new batch.
### Enumerations
- [PaymentCardReaderStore.StoreError](./paymentcardreaderstore/storeerror.md)
  Values that describes errors related to the payments store.

## Relationships

### Conforms To
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Accepting payments offline
- [func prepareStoreAndForward() async throws -> StoreAndForwardPaymentCardReaderSession](./paymentcardreader/preparestoreandforward%28%29.md)
  Configures the pipeline for reading payment or loyalty cards in Store and Forward mode.
- [class StoreAndForwardPaymentCardReaderSession](./storeandforwardpaymentcardreadersession.md)
  The object you use to start reading a contactless payment or loyalty card in Store and Forward mode.
- [struct StoreAndForwardBatch](./storeandforwardbatch.md)
  A structure that stores the data to send to the payment service provider to process.
- [StoreAndForwardBatch.StoredPaymentCardReadResult](./storeandforwardbatch/storedpaymentcardreadresult.md)
  A result structure that represents each payment the framework read using a Store and Forward session.
- [struct StoreAndForwardBatchDeletionToken](./storeandforwardbatchdeletiontoken.md)
  A secure token that you use to delete a Store and Forward batch.
- [struct StoreAndForwardStatus](./storeandforwardstatus.md)
  A structure that describes the Store and Forward session status.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/paymentcardreaderstore)*
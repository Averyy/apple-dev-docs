# StoreAndForwardStatus

**Framework**: Proximity Reader  
**Kind**: struct  
**Role**: Structure

A structure that describes the Store and Forward session status.

**Availability**:
- iOS 18.4+
- iPadOS 18.4+
- Mac Catalyst 18.4+

## Declaration

```swift
struct StoreAndForwardStatus
```

## Overview

A session’s `StoreAndForwardStatus` tells you when the Store and Forward session expires and how many successful reads the framework performed using a Store and Forward session.

Call [`status()`](./storeandforwardpaymentcardreadersession/status%28%29.md) to get the current Store and Forward status for your device.

## Topics

### Getting the status
- [let expiration: Date](./storeandforwardstatus/expiration.md)
  The date when the Store and Forward session expires.
- [let readCount: Int](./storeandforwardstatus/readcount.md)
  The number of successful reads the framework performed using a Store and Forward session.

## Relationships

### Conforms To
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Accepting payments offline
- [func prepareStoreAndForward() async throws -> StoreAndForwardPaymentCardReaderSession](./paymentcardreader/preparestoreandforward%28%29.md)
  Configures the pipeline for reading payment or loyalty cards in Store and Forward mode.
- [class StoreAndForwardPaymentCardReaderSession](./storeandforwardpaymentcardreadersession.md)
  The object you use to start reading a contactless payment or loyalty card in Store and Forward mode.
- [struct PaymentCardReaderStore](./paymentcardreaderstore.md)
  A structure that manages the store that contains all the Store and Forward reads.
- [struct StoreAndForwardBatch](./storeandforwardbatch.md)
  A structure that stores the data to send to the payment service provider to process.
- [StoreAndForwardBatch.StoredPaymentCardReadResult](./storeandforwardbatch/storedpaymentcardreadresult.md)
  A result structure that represents each payment the framework read using a Store and Forward session.
- [struct StoreAndForwardBatchDeletionToken](./storeandforwardbatchdeletiontoken.md)
  A secure token that you use to delete a Store and Forward batch.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/storeandforwardstatus)*
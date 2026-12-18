# fetchPaymentCardReaderStore()

**Framework**: Proximity Reader  
**Kind**: method  
**Role**: Instance Method

Returns a store containing the read results the framework obtained using a Store and Forward session.

**Availability**:
- iOS 18.4+
- iPadOS 18.4+
- Mac Catalyst 18.4+

## Declaration

```swift
func fetchPaymentCardReaderStore() throws -> PaymentCardReaderStore
```

## Return Value

[`PaymentCardReaderStore`](../paymentcardreaderstore.md) when successful.

## Discussion

> **Throws**: [`PaymentCardReaderError`](../paymentcardreadererror.md) if the method fails to retrieve the store.

## See Also

### Using Store and Forward mode
- [func prepareStoreAndForward() async throws -> StoreAndForwardPaymentCardReaderSession](./preparestoreandforward%28%29.md)
  Configures the pipeline for reading payment or loyalty cards in Store and Forward mode.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/paymentcardreader/fetchpaymentcardreaderstore())*
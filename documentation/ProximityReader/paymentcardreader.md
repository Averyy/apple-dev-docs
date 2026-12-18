# PaymentCardReader

**Framework**: Proximity Reader  
**Kind**: class  
**Role**: Class

An object you use to configure Tap to Pay on iPhone on the current device.

**Availability**:
- iOS 15.4+
- iPadOS 15.4+
- Mac Catalyst 17.0+

## Declaration

```swift
class PaymentCardReader
```

## Mentions

- [Adding support for Tap to Pay on iPhone to your app](./adding-support-for-tap-to-pay-on-iphone-to-your-app.md)

## Overview

Use a `PaymentCardReader` object to prepare the device to accept contactless payments and loyalty cards with Tap to Pay on iPhone. Check [`isSupported`](./paymentcardreader/issupported.md), then call [`prepare(using:)`](./paymentcardreader/prepare%28using%29.md) to configure the device and obtain a [`PaymentCardReaderSession`](./paymentcardreadersession.md). Use the session to read cards.

Tap to Pay on iPhone requires the Tap to Pay on iPhone entitlement and a participating payment service provider that’s Level 3 certified. It follows the PCI MPoC Standard, which uses Level 2 certified payment kernels and a user interface for reading contactless payment cards. To request the entitlement, see [Setting up Tap to Pay on iPhone](./setting-up-the-entitlement-for-tap-to-pay-on-iphone.md).

## Topics

### Using Store and Forward mode
- [func prepareStoreAndForward() async throws -> StoreAndForwardPaymentCardReaderSession](./paymentcardreader/preparestoreandforward%28%29.md)
  Configures the pipeline for reading payment or loyalty cards in Store and Forward mode.
- [func fetchPaymentCardReaderStore() throws -> PaymentCardReaderStore](./paymentcardreader/fetchpaymentcardreaderstore%28%29.md)
  Returns a store containing the read results the framework obtained using a Store and Forward session.
### Creating a payment reader
- [init(options: PaymentCardReader.Options)](./paymentcardreader/init%28options%29.md)
  Creates a payment card reader with the specified options.
- [PaymentCardReader.Options](./paymentcardreader/options-swift.struct.md)
  Additional information you use to configure a payment card reader.
### Getting the feature availability
- [static let isSupported: Bool](./paymentcardreader/issupported.md)
  A Boolean value that indicates whether this device model supports Tap to Pay on iPhone.
### Configuring Tap to Pay on iPhone
- [func prepare(using: PaymentCardReader.Token) async throws -> PaymentCardReaderSession](./paymentcardreader/prepare%28using%29.md)
  Configures the pipeline for reading payment or loyalty cards.
### Displaying the Tap to Pay on iPhone’s terms and conditions
- [func isAccountLinked(using: PaymentCardReader.Token) async throws -> Bool](./paymentcardreader/isaccountlinked%28using%29.md)
  A Boolean value that indicates whether the account is already linked.
- [func linkAccount(using: PaymentCardReader.Token) async throws](./paymentcardreader/linkaccount%28using%29.md)
  Presents a sheet for the merchant to accept Tap to Pay on iPhone’s Terms and Conditions on a device.
- [func relinkAccount(using: PaymentCardReader.Token) async throws](./paymentcardreader/relinkaccount%28using%29.md)
  Presents a sheet for the merchant to re-accept Tap to Pay on iPhone’s Terms and Conditions on a device using a different Apple Account.
- [PaymentCardReader.Token](./paymentcardreader/token.md)
  A secure token that you receive from your participating payment service provider.
### Observing reader events
- [let events: AsyncStream<PaymentCardReader.Event>](./paymentcardreader/events.md)
  A stream of events you receive indicating the activities of the payment card reader.
- [PaymentCardReader.Event](./paymentcardreader/event.md)
  An event you receive indicating the state or activity of the payment card reader.
### Getting the configuration details
- [var readerIdentifier: String](./paymentcardreader/readeridentifier.md)
  The unique identifier for this card reader.
- [let options: PaymentCardReader.Options](./paymentcardreader/options-swift.property.md)
  The defined configuration settings when the reader was created.
### Deprecated
- [let id: String](./paymentcardreader/id.md)
  A unique identifier for this object.
- [func prepare(using: PaymentCardReader.Token, updateHandler: ((PaymentCardReader.UpdateEvent) -> Void)?) async throws -> PaymentCardReaderSession](./paymentcardreader/prepare%28using,updatehandler%29.md)
  Configures the pipeline for reading payment or loyalty cards.
- [PaymentCardReader.UpdateEvent](./paymentcardreader/updateevent.md)
  An event you receive during the configuration of the payment system.

## Relationships

### Conforms To
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Payment cards
- [Payment cards](./payment-cards.md)
  Accept contactless payments and read loyalty passes with Tap to Pay on iPhone.
- [class PaymentCardReaderSession](./paymentcardreadersession.md)
  The object you use to start reading a contactless payment or loyalty card.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/paymentcardreader)*
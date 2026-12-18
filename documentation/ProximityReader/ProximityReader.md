# Proximity Reader

**Framework**: Proximity Reader  
**Kind**: module  
**Role**: Framework

Accept contactless payments, read identity documents and loyalty passes, and engage customers in store using your iPhone.

**Availability**:
- iOS 15.4+
- iPadOS 15.4+
- Mac Catalyst 15.4+

## Mentions

- [Adding support for Tap to Pay on iPhone to your app](./adding-support-for-tap-to-pay-on-iphone-to-your-app.md)
- [Adding support for Tap to Share to your app](./adding-support-for-tap-to-share-to-your-app.md)
- [Adopting the Verifier API in your iPhone app](./adopting-the-verifier-api-in-your-iphone-app.md)

## Overview

The ProximityReader framework covers contactless payment cards, digital wallet cards and identity passes, and in-store customer engagement. Use it to bring these in-person experiences to your iPhone app without additional hardware, from accepting payments with Tap to Pay on iPhone to exchanging information with a customer’s device with Tap to Share.

Some features require you to coordinate with a participating payment service provider that’s Level 3 certified, and to request an entitlement from Apple. For information on requesting the Tap to Pay on iPhone entitlement, see [Setting up Tap to Pay on iPhone](./setting-up-the-entitlement-for-tap-to-pay-on-iphone.md).

> **Note**: Tap to Pay on iPhone follows the PCI MPoC Standard, which uses Level 2 certified payment kernels and a user interface for reading contactless payment cards. For more information about the security implementation, see [Tap to Pay on iPhone security](https://support.apple.com/guide/security-pdf/sec72cb155f4/web).

## Topics

### Payment cards
- [Payment cards](./payment-cards.md)
  Accept contactless payments and read loyalty passes with Tap to Pay on iPhone.
- [class PaymentCardReader](./paymentcardreader.md)
  An object you use to configure Tap to Pay on iPhone on the current device.
- [class PaymentCardReaderSession](./paymentcardreadersession.md)
  The object you use to start reading a contactless payment or loyalty card.
### Mobile documents
- [Mobile documents](./mobile-documents.md)
  Read and verify mobile driver’s licenses and other identity documents with the Verifier API.
- [class MobileDocumentReader](./mobiledocumentreader.md)
  An object for configuring mobile document reading on the current device.
- [class MobileDocumentReaderSession](./mobiledocumentreadersession.md)
  The object you use to start reading a mobile document.
### Customer engagement
- [Customer engagement](./customer-engagement.md)
  Exchange information with customers, such as sign-ups, shopping carts, and payments, with Tap to Share.
- [class CustomerEngagementSession](./customerengagementsession.md)
  The object you create to discover a customer’s device and send requests to the customer.
- [enum CustomerEngagement](./customerengagement.md)
  An enumeration of the shared data between the merchant and customer.
### Merchant education
- [Merchant education](./merchant-education.md)
  Show merchants how to accept contactless payments with Tap to Pay on iPhone.
- [class ProximityReaderDiscovery](./proximityreaderdiscovery.md)
  An object that presents a UI with information about how to use Tap to Pay on iPhone.
### Variables
- [ProximityReaderVersionNumber](./proximityreaderversionnumber.md)
  Project version number for ProximityReader.
- [ProximityReaderVersionString](./proximityreaderversionstring.md)
  Project version string for ProximityReader.


---

*[View on Apple Developer](https://developer.apple.com/documentation/ProximityReader)*
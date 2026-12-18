# Wallet Passes

**Framework**: Wallet Passes  
**Kind**: module  
**Role**: Web Service

Create, distribute, and update passes for the Wallet app.

**Availability**:
- iOS 6.0+
- iPadOS 6.0+
- watchOS 2.0+

## Overview

*Passes* are digital representations of information that previously might have been distributed on paper, plastic, or some other physical item. Passes enable people to take action, including board a flight, attend an event, or redeem a coupon. Use the Wallet Passes framework to create dynamic, interactive passes that stay up-to-date and provide people with relevant information.

![An illustration showing three different passes. One pass is an annual pass for an art museum, the center pass shows an event pass for a soccer event, and the pass on the right is an airline boarding pass for a flight.](https://developer.apple.com/tutorials/images/com.apple.walletpasses/wallet-passes-overview@2x.png)

With this framework you can:

- Create boarding passes, event tickets, store cards, coupons, and generic passes.
- Update the pass contents in real-time.
- Display multiple upcoming events on a single ticket.
- Integrate with system features like Maps, notifications, and Live Activities.
- Support automatic pass updates with flight tracking for boarding passes.

To enable a person to install your pass, you’ll:

- Create the source for a pass.
- Build a distributable pass from the source.
- Distribute a pass.

You can further tailor passes for a personalized experience and make live updates to different kinds of passes through your server.

## Topics

### Essentials
- [Creating a pass with Pass Designer](./creating-a-pass-with-pass-designer.md)
  Construct and customize a variety of pass styles with this easy-to-use tool.
- [Creating a Poster Generic Pass](./creating-a-poster-generic-pass.md)
  Construct a digital pass with information that enables people to take action.
- [Creating the Source for a Pass](./creating-the-source-for-a-pass.md)
  Create the directory structure and add source files and images to define a pass.
- [Building a Pass](./building-a-pass.md)
  Build a distributable pass.
- [Defining the metadata of your Wallet Pass](./defining-the-metadata-of-your-wallet-pass.md)
  Provide customizable information for your Wallet Pass.
- [Distributing and updating a pass](./distributing-and-updating-a-pass.md)
  Distribute a pass to your users or update an existing pass.
- [object Pass](./pass.md)
  An object that represents a pass.
- [object PassFields](./passfields.md)
  An object that represents the groups of fields that display information on the front and back of a pass.
### Boarding passes
- [Creating dynamic airline boarding passes by using semantic tags](./creating-dynamic-airline-boarding-passes-by-using-semantic-tags.md)
  Provide live and interactive passenger information by adding machine-readable data to boarding passes.
- [object Pass.BoardingPass](./pass/boardingpass-data.dictionary.md)
  An object that represents the groups of fields that display the information for a boarding pass.
- [object SemanticTags](./semantictags.md)
  An object that contains machine-readable metadata the system uses to offer a pass and suggest related actions.
- [object SemanticTagType](./semantictagtype.md)
  A compilation of data object types for semantic tags.
### Coupon passes
- [Creating a coupon pass](./creating-a-coupon-pass.md)
  Construct a digital pass for discounts and special offers.
- [object Pass.Coupon](./pass/coupon-data.dictionary.md)
  An object that represents the groups of fields that display the information for a coupon.
### Event passes
- [Creating a poster event pass using semantic tags](./creating-an-event-pass-using-semantic-tags.md)
  Use semantic tags to provide up-to-date information for event passes.
- [object Pass.EventTicket](./pass/eventticket-data.dictionary.md)
  An object that represents the groups of fields that display the information for an event ticket.
- [object SemanticTags](./semantictags.md)
  An object that contains machine-readable metadata the system uses to offer a pass and suggest related actions.
- [object SemanticTagType](./semantictagtype.md)
  A compilation of data object types for semantic tags.
- [object UpcomingPassInformationEntry](./upcomingpassinformationentry.md)
  An object that represents the ordered list of all upcoming pass information entries.
- [object UpcomingPassInformationEntryType](./upcomingpassinformationentrytype.md)
  An object that represents a upcoming pass information entry for an specific upcoming event.
### Generic passes
- [Creating a Poster Generic Pass](./creating-a-poster-generic-pass.md)
  Construct a digital pass with information that enables people to take action.
- [object Pass.Generic](./pass/generic-data.dictionary.md)
  An object that represents the groups of fields that display the information for a generic pass.
### Store card passes
- [Creating a store card pass](./creating-a-store-card-pass.md)
  Construct a digital pass for store loyalty and gift cards.
- [object Pass.StoreCard](./pass/storecard-data.dictionary.md)
  An object that represents groups of fields that show the information for a store card.
### Pass updates
- [Adding a Web Service to Update Passes](./adding-a-web-service-to-update-passes.md)
  Implement a web server to register, update, and unregister a pass on a device.
- [Register a Pass for Update Notifications](./register-a-pass-for-update-notifications.md)
  Set up change notifications for a pass on a device.
- [Get the List of Updatable Passes](./get-the-list-of-updatable-passes.md)
  Send the serial numbers for updated passes to a device.
- [Send an Updated Pass](./send-an-updated-pass.md)
  Create and sign an updated pass, and send it to the device.
- [Unregister a Pass for Update Notifications](./unregister-a-pass-for-update-notifications.md)
  Stop sending update notifications for a pass on a device.
- [Log a Message](./log-a-message.md)
  Record a message on your server.
- [object PushToken](./pushtoken.md)
  An object that contains the push notification token for a registered pass on a device.
- [object SerialNumbers](./serialnumbers.md)
  An object that contains serial numbers for the updatable passes on a device.
- [object LogEntries](./logentries.md)
  An object that contains an array of messages.
### Personalized passes
- [Return a Personalized Pass](./return-a-personalized-pass.md)
  Create and sign a personalized pass, and send it to a device.
- [object PersonalizationDictionary](./personalizationdictionary.md)
  An object that contains the information you use to personalize a pass.


---

*[View on Apple Developer](https://developer.apple.com/documentation/WalletPasses)*
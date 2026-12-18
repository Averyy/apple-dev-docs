# DisplayMessageAction

**Framework**: StoreKit  
**Kind**: struct  
**Role**: Structure

An instance that asks StoreKit to display an App Store message, if appropriate.

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.0+
- visionOS 1.0+

## Declaration

```swift
@MainActor
struct DisplayMessageAction
```

## Mentions

- [Testing price increase consent in Xcode](./testing-price-increase-consent-in-xcode.md)

## Overview

A StoreKit message represents a sheet that appears over your app to display important information from the App Store to the customer. Messages have a reason, indicated by the [`reason`](./message/reason-swift.property.md) value. StoreKit retrieves any messages from the App Store each time your app launches, and presents them by default. Your app can optionally delay or suppress App Store messages by listening for the messages and determining the appropriate time to ask the system to display them.

To use this API, read the [`displayStoreKitMessage`](../SwiftUI/environmentvalues/displaystorekitmessage.md) environment value to get an instance of the structure for a given [`Environment`](../SwiftUI/environment.md). Call the instance to ask StoreKit to display the App Store message. StoreKit displays a message only if it’s still pending. It doesn’t display expired messages. You call the instance directly because it defines a [`callAsFunction(_:)`](./displaymessageaction/callasfunction%28_%29.md) method that Swift calls when you call the instance.

> **Note**:  If your app uses [`UIWindowScene`](../UIKit/uiwindowscene.md) and not SwiftUI views, use [`display(in:)`](./message/display%28in%29.md) instead.

The following code example listens for App Store messages and decides whether to defer them by saving them to an array, display them immediately, or suppress them. A private function that the app calls according to its logic asks the system to display all the deferred messages.

```swift
import SwiftUI
import StoreKit

struct MessageExampleView: View {
    @Environment(\.displayStoreKitMessage) private var displayStoreMessage
    @State private var deferredMessages = [Message]()
    
    enum MessageBehavior {
        // Display the message at a later time.
        case displayLater
        // Display the message immediately.
        case displayNow
        // Do not display the message.
        case ignore
    }

    var body: some View {
        Text("Hello World")
        .task {
            for await message in StoreKit.Message.messages {
                let behavior = processMessage(message)
                switch behavior {
                    case .displayNow:
                        try? displayStoreMessage(message)
                    case .displayLater:
                        // Save the message to display it later.
                        deferredMessages.append(message)
                    case .ignore:
                        // Suppresses the message.
                        break
                }
            }
        }
    }
        
    private func processMessage(_ message: Message) -> MessageBehavior { 
        var messageBehavior: MessageBehavior

        // Add your logic here to determine how your app should handle the message.

        return messageBehavior
    }
    
    // Call this function when the app is ready to display deferred messages.
    @MainActor private func displayDeferredMessages() {
        for message in deferredMessages {
            try? displayStoreMessage(message)
        }
        deferredMessages.removeAll()
    }
}
```

## Topics

### Displaying the message
- [func callAsFunction(Message) throws](./displaymessageaction/callasfunction%28_%29.md)
  Tells StoreKit to display the App Store message, if appropriate.

## Relationships

### Conforms To
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Messages
- [struct Message](./message.md)
  An instance for receiving and displaying App Store messages in your app.
- [Message.Reason](./message/reason-swift.struct.md)
  Reasons for the App Store messages.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/displaymessageaction)*
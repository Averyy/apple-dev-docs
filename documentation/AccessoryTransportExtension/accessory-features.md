# Accessory features

**Framework**: Accessory Transport Extension  
**Role**: API Collection

Declare and handle the features that carry data between your accessory and your app.

## Overview

With the exception of Wi-Fi network sharing, every scenario Accessory Transport Extension supports for moving data between a connected accessory and an iPhone relies on the *feature* model. You implement an [`AccessoryDataProvider`](./accessorydataprovider.md) extension that declares the features you support, and the system routes each feature’s data to the handler you write. Each session is scoped to one feature. The framework defines the complete set of features, and you can’t add your own, though a worker feature lets you carry data in a format your app defines.

Other frameworks extend the feature model to add their own features. The exception is the accessory worker and accessory GPU worker, which the Accessory Transport Extension framework defines directly:

- **Notification forwarding**: Delivers iOS system notifications to your accessory. See [`NotificationsForwarding`](../AccessoryNotifications/notificationsforwarding.md) and [Receiving iOS notifications on an accessory](./receiving-ios-notifications-on-an-accessory.md).
- **Live Activity forwarding**: Delivers Live Activity status updates and alerts to your accessory. See [`LiveActivityForwarding`](../AccessoryLiveActivities/liveactivityforwarding.md).
- **Audio accessory head tracking**: Forwards head-position sensor data from an audio accessory you develop to the system’s spatial audio renderer. See [`AudioAccessoryHeadTracking`](../AudioAccessoryKit/audioaccessoryheadtracking.md).
- **Accessory worker**: Carries data in a format your app defines between your data provider and transport extensions. See [`AccessoryWorker`](./accessoryworker.md) and [Sending data to an accessory in the background](./sending-data-to-an-accessory-in-the-background.md).
- **Accessory GPU worker**: Carries data, like an accessory worker, under a sandbox profile that permits GPU access. See [`AccessoryGPUWorker`](./accessorygpuworker.md).

For a framework-defined feature, such as notification forwarding, the system starts the session. For example, an incoming iOS system notification starts a notification-forwarding session without a call from your app.

Worker features differ from framework-defined features in two ways. Your app defines the format for both sending and receiving, and your transport extension starts every session in response to an event from your accessory. Enroll a worker feature for each accessory by calling [`requestAuthorization(for:)`](./accessoryworker/requestauthorization%28for%29.md). When your app enrolls a feature, the enrollment takes effect immediately without prompting the person. Enrollment belongs to your app and lasts until the person unpairs the accessory or removes your app. Other features use the authorization flow of their related framework.

## Declare a feature

To use a feature:

1. Add the feature’s identifier to your data provider extension’s `EXCapabilities` key.
2. Declare the feature in your extension’s `extensionPoint` body with a closure that creates your handler.
3. Implement the handler to respond to the feature’s events.
4. For a worker feature, enroll the feature for the accessory from your app during initial pairing with [AccessorySetupKit](../AccessorySetupKit/AccessorySetupKit.md), or from your transport extension, and then open the session from your transport extension.

> **Note**: The `EXCapabilities` key is the feature’s [`featureID`](./accessoryfeature/featureid.md); it differs from [`sessionID`](./transportmessage/sessionid.md), a UUID that your transport extension reads to discern which feature an incoming message belongs to for a paired accessory. The data provider’s [`sessionID`](./accessoryfeaturesession/sessionid.md) shares that value.

## Open a worker feature session

A feature session carries data for a single feature. It’s distinct from the [`AccessoryTransportSession`](./accessorytransportsession.md) that connects your transport extension to the system for one accessory. Every feature defines a capability that conforms to [`AccessoryFeatureSession`](./accessoryfeaturesession.md), and is launched in the data provider. Worker features also utilize a transport extension, which conforms to [`AccessoryFeatureRuntimeSession`](./accessoryfeatureruntimesession.md). For the other features, the system delivers data to your transport extension through [`messageReceived(_:completion:)`](./accessorytransportsession/eventhandler/messagereceived%28_,completion%29.md).

To open the data provider’s feature session, call [`makeFeatureSession(_:)`](./accessorytransportsession/makefeaturesession%28_%29.md) from your transport extension when your accessory reports a change, then call [`activate()`](./accessoryfeatureruntimesession/activate%28%29.md). Each app can have one live session per feature for each accessory. Two apps that share an accessory can each have a live session for the same feature at the same time. For more information on worker features, see [Sending data to an accessory in the background](./sending-data-to-an-accessory-in-the-background.md).

The system applies runtime limits to worker features. For an accessory worker, the system doesn’t limit how many tasks your app runs or how long each task runs. For an accessory GPU worker, the system limits the number of tasks your app runs in a given period and stops each task after three minutes. Do intensive work with the GPU worker, and stop every task as soon as its work finishes. For more information, see [`AccessoryGPUWorker`](./accessorygpuworker.md).

## Confirm the start of a session

The system calls [`sessionStarted(_:)`](./accessoryfeatureruntimesessionhandler/sessionstarted%28_%29.md) once your feature session is ready to run.

Returning from [`activate()`](./accessoryfeatureruntimesession/activate%28%29.md) doesn’t mean the session started. If your app hasn’t enrolled the feature for the accessory, `activate()` returns without an error and the session stays registered, with no timeout. Check the feature’s enrollment status (for example, with [`authorizationStatus(for:)`](./accessoryworker/authorizationstatus%28for%29.md)) before opening a session, rather than relying on an error.

## Share an accessory with other apps

The way an app accesses an accessory depends on how the person set it up:

- When a person sets up the accessory through [proximity-triggered pairing](https://developer.apple.com/proximity-pairing/), the system automatically gives access to the companion app that you register for the accessory as soon as the person installs it.
- When an app sets up the accessory with [AccessorySetupKit](../AccessorySetupKit/AccessorySetupKit.md), the first app to request setup pairs the accessory. Every other app requests shared access to the accessory, even if the other app is the accessory’s companion app.

To use the accessory from another app, share an identifier for the accessory with the app using your own mechanism, such as through your companion app, and then show the picker by calling the AccessorySetupKit method [`showPicker(for:completionHandler:)`](../AccessorySetupKit/asaccessorysession/showpicker%28for,completionhandler%29.md). You can use one of these identifiers for the argument display-items ([`ASMigrationDisplayItem`](../AccessorySetupKit/asmigrationdisplayitem.md)) array:

- **Bluetooth peripheral identifier**: A unique ID for the accessory; you can share it with every app.
- **Wi-Fi hotspot SSID**: Also identifies the accessory and you can share it with any app.
- **Wi-Fi Aware paired device ID**: Belongs to a single app. Share it with the second app so it can find the accessory. Use your own mechanism to share the ID, such as your cloud service, a shared account, or an app group container. After the second app adds the accessory, the system generates a new ID for the app, and the ID you shared stops working.

Create a [`CBCentralManager`](../CoreBluetooth/cbcentralmanager.md) only after the picker finishes; AccessorySetupKit doesn’t give access to the accessory if you create [`CBCentralManager`](../CoreBluetooth/cbcentralmanager.md) too soon.

The system asks the person to approve sharing the accessory with the app; the app can’t use the accessory until the person approves the prompt. If the person approves, the app shares the existing pairing. The system doesn’t pair the accessory again over Bluetooth or Wi-Fi Aware, and the first app keeps its access to the accessory. When the person removes an app’s access, the system ends the app’s background work if needed, unless the removed app is the accessory’s companion app, as shown in Settings.

Each app enrolls its own worker features by calling [`requestAuthorization(for:)`](./accessoryworker/requestauthorization%28for%29.md) or [`requestAuthorization(for:)`](./accessorygpuworker/requestauthorization%28for%29.md), and the system applies limits to each app’s extensions separately. Every app that enrolls needs to know how to communicate with the accessory, including its custom protocol, whether or not the app’s developer makes the accessory.

When your app shares an accessory with another app, each app continues to have access to the accessory. To replace an older version of your app with a new app, add the [`App Replacement`](../BundleResources/entitlements/com.apple.developer.superseded-application-identifiers.md) entitlement to the new app. If the person agrees to the replacement, the system moves the accessory to your new app, removing accessory access from the replaced app.

## Topics

### Declaring features
- [protocol AccessoryFeature](./accessoryfeature.md)
  A protocol that identifies a kind of work that the framework carries between your accessory and your app.
- [protocol AccessoryDataProvider](./accessorydataprovider.md)
  A protocol for an extension that provides your accessory’s data for one or more of the framework’s features.
### Managing feature sessions
- [protocol AccessoryFeatureSession](./accessoryfeaturesession.md)
  A protocol that represents the session’s data provider.
- [protocol AccessoryFeatureSessionHandler](./accessoryfeaturesessionhandler.md)
  A protocol that receives events from a data provider extension’s feature session.
- [protocol AccessoryFeatureRuntimeSession](./accessoryfeatureruntimesession.md)
  A protocol that represents a feature session’s transport extension.
- [protocol AccessoryFeatureRuntimeSessionHandler](./accessoryfeatureruntimesessionhandler.md)
  A protocol that receives events from a transport extension’s feature session.
### Checking feature authorization
- [enum AccessoryFeatureAuthorizationStatus](./accessoryfeatureauthorizationstatus.md)
  A status that describes whether the system authorizes a feature for an accessory.
### Supporting background work
- [struct AccessoryWorker](./accessoryworker.md)
  A feature that carries data between your data provider and transport extensions.
- [struct AccessoryGPUWorker](./accessorygpuworker.md)
  A feature for GPU work that carries data between your data provider and transport extensions.


---

*[View on Apple Developer](https://developer.apple.com/documentation/accessorytransportextension/accessory-features)*
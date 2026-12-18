# visionOS 27.3 Release Notes

**Framework**: visionOS Release Notes  
**Role**: Article

Update your apps to use new features, and test your apps against API changes.

## Overview

The visionOS 27.3 SDK provides support to develop apps for Apple Vision Pro devices running visionOS 27.3. The SDK comes bundled with Xcode 27.3. For information on the compatibility requirements for Xcode 27.3, see [Xcode 27.3 Release Notes](../Xcode-Release-Notes/xcode-27_3-release-notes.md).

### App Intents

#### New Features

- The Video schema domain is now available for apps to integrate with Siri AI on tvOS, iOS, macOS, and visionOS. (189805051)

### Core Image

#### New Features

- `CIRAWFilter` now relies on resources that aren’t included with the operating system. To download them, use the `downloadresources` and `downloadallresources` methods of `CIRAWFilter`. (190766743)

### Siri

#### Known Issues

- The Siri AI Developer Preview is available for testing on devices that support Apple Intelligence running iOS, iPadOS, macOS, or visionOS 27.3 or later, in regions where Apple Intelligence and Siri AI are available. On a qualifying device, the Developer Preview is available for your app when you do either of the following:

  - Build your app with Xcode, sign it with a development profile, and run it on the device.
  - Distribute your app to internal testers in TestFlight.

  If you distribute your app to external testers in TestFlight or publish it on the App Store, the Developer Preview functionality is unavailable for your app. In those cases, Siri AI understands only actions and content that fit system-defined app schema domains.

  > ❗ **Important**: During the Siri AI Developer Preview, the App Intents API and Siri functionality might change.

  For more information, see [Siri AI Developer Preview](../AppIntents/siri-ai-developer-preview.md). (193355863)

### Spatial Accessories

#### New Features

- Spatial accessory tracking quality improvements. To get these improvements, retrain your accessories and regenerate their reference accessory bundles using macOS 27.3 or later and Xcode 27.3 or later. (195357383)
- Spatial accessory tracking can now track two accessories at the same time, including two of the same accessory. (195394953)

### StoreKit Testing in Xcode

#### Resolved Issues

- Fixed: Making an in-app purchase for a subscription that is a member of a subscription bundle incorrectly allows the user to unbundle instead of throwing an error. (186018916)
- Fixed: When you launch an app that uses `SKTestSession` for the first time, some StoreKit Test API calls might hang. (186670057) (FB24651858)

## See Also

### visionOS 27
- [visionOS 27.4 Beta Release Notes](./visionos-27_4-release-notes.md)
  Update your apps to use new features, and test your apps against API changes.
- [visionOS 27.2 Release Notes](./visionos-27_2-release-notes.md)
  Update your apps to use new features, and test your apps against API changes.
- [visionOS 27 Release Notes](./visionos-27-release-notes.md)
  Update your apps to use new features, and test your apps against API changes.


---

*[View on Apple Developer](https://developer.apple.com/documentation/visionos-release-notes/visionos-27_3-release-notes)*
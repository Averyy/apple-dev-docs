# Distribution

**Framework**: Xcode

Prepare your app and share it with your team, beta testers, and customers.

## Overview

Xcode provides distribution methods for every stage of developing, testing, and releasing your app, including TestFlight and App Store distribution.

> **Note**: You need an Apple Developer Program membership to use these methods and add some capabilities to your app. For more information, see [Joining the Apple Developer Program](./joining-the-apple-developer-program.md).

## Distribution methods

To distribute your app, you create an archive, select a distribution method, and then follow distribution-specific steps.

Choose a distribution method based on your app’s platform and development stage. To test your app in real world-scenarios on physical devices, distribute it to your own devices or upload builds to App Store Connect and distribute them through TestFlight. Then submit the last build you test to the App Store.

The possible distribution methods are:

- **App Store Connect**: Distribute builds for testing through TestFlight or submit release builds to the App Store. For more information, see [Distributing your app for beta testing and releases](./distributing-your-app-for-beta-testing-and-releases.md).
- **TestFlight Internal Only**: Distribute builds for testing through TestFlight to select team members. For more information, see [Distributing your app for beta testing and releases](./distributing-your-app-for-beta-testing-and-releases.md).
- **Release Testing**: Distribute your iOS, iPadOS, tvOS, visionOS, or watchOS builds for testing on your own devices. For more information, see [Distributing apps to your development devices](./distributing-apps-to-your-development-devices.md).
- **Enterprise**: Distribute your iOS, iPadOS, tvOS, visionOS, or watchOS app to members of your organization through the [Apple Developer Enterprise Program](https://developer.apple.com/programs/enterprise).
- **Direct Distribution**: Distribute a notarized macOS app directly to people without going through TestFlight or the App Store. For more information, see [Notarizing macOS software before distribution](../Security/notarizing-macos-software-before-distribution.md).
- **Debugging**: Distribute builds for debugging on your own devices. This enables sandbox testing environments for some [Capabilities](./capabilities.md) that support them. For more information, see [Distributing apps to your development devices](./distributing-apps-to-your-development-devices.md).
- **Custom**: Distribute your app with custom settings. For more information, see [Customizing your distribution method](./customizing-your-distribution-method.md).

If you use Xcode Cloud, you can create workflows that distribute builds through TestFlight and submit builds to the App Store for you. For more information, see [Distributing your Xcode Cloud builds through TestFlight](./distributing-your-xcode-cloud-builds-through-testflight.md).

## Topics

### Essentials
- [Joining the Apple Developer Program](./joining-the-apple-developer-program.md)
  Enroll in the Apple Developer Program to distribute your app and add capabilities.
- [Preparing your app for distribution](./preparing-your-app-for-distribution.md)
  Configure the information property list and add icons before you distribute your app.
- [Changing the bundle identifier](./changing-the-bundle-identifier.md)
  Modify your app’s bundle identifier and update it anywhere it appears.
- [Creating an archive of your app](./creating-an-archive-of-your-app.md)
  Build an archive of your app that Xcode can package for distribution.
### Distribution and release
- [Distributing your app for beta testing and releases](./distributing-your-app-for-beta-testing-and-releases.md)
  Upload your archive using Xcode, share it with testers through TestFlight, and submit it to App Review.
- [Distributing apps to your development devices](./distributing-apps-to-your-development-devices.md)
  Test apps on your own devices that you register in your developer account.
- [Locating device identifiers](./locating-device-identifiers.md)
  Get the unique identifier for a device before registering it in your developer account.
- [Packaging Mac software for distribution](./packaging-mac-software-for-distribution.md)
  Build a zip archive, disk image, or installer package for distributing your Mac software.
- [Customizing your distribution method](./customizing-your-distribution-method.md)
  Manage distribution settings yourself instead of choosing presets with common configurations.
### Code signing
- [Creating distribution-signed code for macOS](./creating-distribution-signed-code-for-the-mac.md)
  Sign Mac code for distribution using either Xcode or command-line tools.
- [Using the latest code signature format](./using-the-latest-code-signature-format.md)
  Update legacy app code signatures so your app runs on current OS releases.
- [Notarizing macOS software before distribution](../Security/notarizing-macos-software-before-distribution.md)
  Give users even more confidence in your macOS software by submitting it to Apple for notarization.
- [Signing a daemon with a restricted entitlement](./signing-a-daemon-with-a-restricted-entitlement.md)
  Wrap a daemon in an app-like structure to use an entitlement thatʼs authorized by a provisioning profile.
- [Synchronizing code signing identities with your developer account](./sharing-your-teams-signing-certificates.md)
  Ensure you and other team members can sign your organization’s code and installer packages in Xcode.
- [TN3125: Inside Code Signing: Provisioning Profiles](../Technotes/tn3125-inside-code-signing-provisioning-profiles.md)
  Learn how provisioning profiles enable third-party code to run on Apple platforms.
### Testing
- [Testing a release build](./testing-a-release-build.md)
  Run your app in simulated user environments to discover and identify deployment errors.
- [Testing your app on beta software](./testing-your-app-on-beta-software.md)
  Run your app on beta software to identify and fix issues before the operating system ships.
### Feedback
- [Viewing and responding to feedback from beta testers](./viewing-and-responding-to-feedback.md)
  Follow up on feedback from beta testers using the Feedback organizer.

## See Also

### Distribution and continuous integration
- [Xcode Cloud](./xcode-cloud.md)
  Automatically build, test, and distribute your apps with Xcode Cloud to verify changes and create high-quality apps.


---

*[View on Apple Developer](https://developer.apple.com/documentation/xcode/distribution)*
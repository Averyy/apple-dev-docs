# Distributing apps to your development devices

**Framework**: Xcode  
**Role**: Article

Test apps on your own devices that you register in your developer account.

## Overview

Before collecting feedback from beta testers using TestFlight, you can distribute builds to a limited set of testers on known devices without having to go through beta app review.

First, use either Xcode or your [developer account](https://developer.apple.com/programs/) to register the devices that you want to test with. Consider that your team has a limited number of devices per product family per year for both development and testing. To restrict your team’s ability to register devices and create App IDs, see [Automatic Signing Controls](https://developer.apple.com/help/account/access/automatic-signing-controls).

Then archive and export your app for distribution. To create an archive of the version you want to distribute, see [Creating an archive of your app](./creating-an-archive-of-your-app.md).

To distribute your app to testers using TestFlight instead, see [Distributing your app for beta testing and releases](./distributing-your-app-for-beta-testing-and-releases.md).

## Register devices automatically in Xcode

Xcode can manage the certificates, identifiers, and profiles for you.

First, use Device Hub to pair your physical devices with your Mac, either wirelessly or with a cable. For more information, see [Managing your simulated and physical devices in Device Hub](./managing-your-simulated-and-physical-devices-in-device-hub.md).

The first time you run your app on a physical device, set up code signing in the Signing & Capabilities pane of the project editor. For more information, see [Set up code signing for physical devices](./running-your-app-on-simulated-or-physical-devices.md#Set-up-code-signing-for-physical-devices).

To register devices using Xcode, toggle on “Automatically manage signing” under Signing. For each device, choose it as the run destination, click the Register Device button under Signing or in the popover if it appears, and click Run. Xcode registers and adds the device to the provisioning profile.

For more information on running apps through Xcode, see [Running your app on simulated or physical devices](./running-your-app-on-simulated-or-physical-devices.md).

## Register devices in your developer account

First, collect the unique device identifiers for your iPhone, iPad, Apple TV, Apple Vision Pro, or Apple Watch devices using either Device Hub or Finder. To get the device identifiers for Mac computers, use System Information. For more information, see [Locating device identifiers](./locating-device-identifiers.md).

Then upload a file containing the device names and identifiers to your developer account. For more information, see [Register multiple devices](https://developer.apple.com/help/account/register-devices/register-multiple-devices) in Developer Account Help.

For more information on managing your devices, including disabling devices you no longer use, see [Devices overview](https://developer.apple.com/help/account/devices/devices-overview) in Developer Account Help.

## Export the app archive

In the Archives organizer, export a version of the app to distribute to testers:

1. Select the archive and click Distribute App.
2. Select Release Testing or Debugging as the method of distribution and then click Distribute.
3. Review the build details in the next sheet and click Export.
4. Select a location to save the exported app and click Export.

![A screenshot of the “Select a method for distribution” sheet in the Archives organizer showing the Release Testing method selected and the Distribute button below.](https://developer.apple.com/tutorials/images/com.apple.Xcode/select-export-distribution-method@2x.png)

Xcode creates a folder that contains a few files. For iOS, iPadOS, tvOS, visionOS, or watchOS apps, the folder contains the iOS Package Archive file (with an `.ipa` extension). For macOS apps, it contains the app bundle.

> **Note**: The Release Testing distribution method isn’t available for macOS apps.

## Install the app on registered devices

Give the exported files to testers so they can install the app on their registered devices using Device Hub or Apple Configurator. For more information on using Device Hub, see [Install apps on devices](./managing-apps-on-devices.md#Install-apps-on-devices). For macOS apps, drag the app bundle to the `/Applications` folder or another folder of your choice on the Mac.

## Test your app on specific devices

For iOS, iPadOS, tvOS, visionOS, and watchOS apps, you can have finer control over the test devices using an ad hoc provisioning profile for distribution that you create in your developer account.

To create a provisioning profile containing a subset of devices, see [Create an ad hoc provisioning profile](https://developer.apple.com/help/account/provisioning-profiles/create-an-ad-hoc-provisioning-profile) in Developer Account Help, where you select which registered devices to include.

To update an existing provisioning profile after you add or remove devices, see [Edit, download, or delete provisioning profiles](https://developer.apple.com/help/account/provisioning-profiles/edit-download-or-delete-profiles).

Then choose your custom provisioning profile when you export your archive for distribution. Testers can run your app only on the devices that you add to the provisioning profile.

## See Also

### Related Documentation
- [Notarizing macOS software before distribution](../Security/notarizing-macos-software-before-distribution.md)
  Give users even more confidence in your macOS software by submitting it to Apple for notarization.
### Distribution and release
- [Distributing your app for beta testing and releases](./distributing-your-app-for-beta-testing-and-releases.md)
  Upload your archive using Xcode, share it with testers through TestFlight, and submit it to App Review.
- [Locating device identifiers](./locating-device-identifiers.md)
  Get the unique identifier for a device before registering it in your developer account.
- [Packaging Mac software for distribution](./packaging-mac-software-for-distribution.md)
  Build a zip archive, disk image, or installer package for distributing your Mac software.
- [Customizing your distribution method](./customizing-your-distribution-method.md)
  Manage distribution settings yourself instead of choosing presets with common configurations.


---

*[View on Apple Developer](https://developer.apple.com/documentation/xcode/distributing-apps-to-your-development-devices)*
# Distributing your app for beta testing and releases

**Framework**: Xcode  
**Role**: Article

Upload your archive using Xcode, share it with testers through TestFlight, and submit it to App Review.

## Overview

> ❗ **Important**: Enroll in the [Apple Developer Program](https://developer.apple.com/programs/) to access TestFlight and distribute your app through the [App Store](https://www.apple.com/app-store/). For more information, see [Joining the Apple Developer Program](./joining-the-apple-developer-program.md).

After you thoroughly test your app in Xcode and on your own devices, distribute it to beta testers using TestFlight. You invite your team or the public to be beta testers. Then view crashes and feedback directly in Xcode. When you’re ready, submit your final build to App Review and publish it on the App Store. You use Xcode to upload your builds to App Store Connect. Then manage the beta testing and release details in App Store Connect.

Before you upload builds, complete Xcode project configuration steps so that your build passes App Store Connect validation checks. For more information, see [Preparing your app for distribution](./preparing-your-app-for-distribution.md).

For all distribution methods, you first create an archive of the version you want to distribute. For more information, see [Creating an archive of your app](./creating-an-archive-of-your-app.md).

After you upload your build, you perform the rest of the publication steps in App Store Connect:

- For more information on the beta testing process, see [TestFlight Overview](https://developer.apple.com/help/app-store-connect/test-a-beta-version/overview-of-testflight) in App Store Connect Help.
- For more information on the review process, see [Overview of submitting for review](https://developer.apple.com/help/app-store-connect/manage-submissions-to-app-review/overview-of-submitting-for-review).
- For more information on making your app available on the App Store, see [Overview of publishing your app on the App Store](https://developer.apple.com/help/app-store-connect/manage-your-apps-availability/overview-of-publishing-your-app-on-the-app-store).

## Validate your app

Before you upload your build to App Store Connect, confirm that it’s ready to distribute through TestFlight or submit to the App Store by validating it.

In the Archives organizer, select your archive in the sidebar and click Validate App in the inspector. In the next sheet, select the Validate option and click the Validate button in the bottom-right corner.

If you need an app record in App Store Connect to continue, Xcode asks you for information to create this record for you. Verify the information in the sheet that appears, such as the app name and bundle ID, and then click Next.

Xcode performs an initial automated validation and reports any issues. Fix issues, such as missing information property list keys, before you upload builds to App Store Connect.

Click Done to dismiss the validation sheet.

## Select a method for distribution and upload your build

In the Archives organizer, select the archive you want to distribute in the detail area and click Distribute App in the inspector. In the sheet that appears, select a distribution method and click Distribute.

![A screenshot of the “Select a method for distribution” sheet in the Archives organizer showing the App Store Connect method selected and the Distribute button below.](https://developer.apple.com/tutorials/images/com.apple.Xcode/select-app-store-distribution-method@2x.png)

- To share your app with internal testers through TestFlight, select TestFlight Internal Only. Then manage internal testers in App Store Connect. For more information, see [Add internal testers](https://developer.apple.com/help/app-store-connect/test-a-beta-version/add-internal-testers).
- To share with external testers or submit to the App Store, select App Store Connect. Then manage your external testers and builds in App Store Connect. For more information, see [Invite external testers](https://developer.apple.com/help/app-store-connect/test-a-beta-version/invite-external-testers) and [View builds and metadata](https://developer.apple.com/help/app-store-connect/manage-builds/view-builds-and-metadata).

> **Note**: If you use TestFlight to distribute your final build, submit that build directly to App Review in App Store Connect instead of uploading it again using Xcode. For more information, see [Choose a build to submit](https://developer.apple.com/help/app-store-connect/manage-builds/choose-a-build-to-submit).

If Xcode prompts you to create an app record, verify the information and click Next.

Xcode begins processing, packaging, and uploading your build. Fix any validation errors that appear and upload the build again. When the upload finishes, click the link at the end of the process to access the builds page for the app in App Store Connect, or click the Export button to access the assets locally.

## Review crash, diagnostic, and metrics reports

If you distribute your app using TestFlight or through the App Store, view crash and diagnostic reports that Apple generates for you in the organizer. Reports are available for people who agree to share diagnostics and usage data with app developers. For TestFlight, view feedback from beta testers and for the App Store, view metrics reports in the organizer too.

For more information on analyzing crash reports, see [Diagnosing issues using crash reports and device logs](./diagnosing-issues-using-crash-reports-and-device-logs.md) and to follow up on feedback, see [Viewing and responding to feedback from beta testers](./viewing-and-responding-to-feedback.md). To view metrics, see [Improving your app’s performance](./improving-your-app-s-performance.md) and [Analyzing the performance of your shipping app](./analyzing-the-performance-of-your-shipping-app.md).

## Combine multiplatform apps in a project or purchase

If you offer related apps on different platforms, combine them in one Xcode project or App Store purchase before you upload your app to make installation more convenient for people. To allow your customers to purchase related apps together from the App Store as a universal purchase or app bundle, see [Offering Universal Purchase](https://developer.apple.com/support/universal-purchase/).

## See Also

### Distribution and release
- [Distributing apps to your development devices](./distributing-apps-to-your-development-devices.md)
  Test apps on your own devices that you register in your developer account.
- [Locating device identifiers](./locating-device-identifiers.md)
  Get the unique identifier for a device before registering it in your developer account.
- [Packaging Mac software for distribution](./packaging-mac-software-for-distribution.md)
  Build a zip archive, disk image, or installer package for distributing your Mac software.
- [Customizing your distribution method](./customizing-your-distribution-method.md)
  Manage distribution settings yourself instead of choosing presets with common configurations.


---

*[View on Apple Developer](https://developer.apple.com/documentation/xcode/distributing-your-app-for-beta-testing-and-releases)*
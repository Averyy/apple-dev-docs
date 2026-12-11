# Testing your app on beta software

**Framework**: Xcode  
**Role**: Article

Run your app on beta software to identify and fix issues before the operating system ships.

## Overview

Beta software lets you find and fix compatibility issues before customers update. Install beta operating systems on physical devices, test both your shipping app and a build of your app made with the beta SDK, and report issues to Apple through Feedback Assistant.

## Install beta software on physical devices

Test on at least one physical device for each platform your app supports, and include devices with different screen sizes and hardware capabilities when your app depends on them. Consider adding concrete guidance, such as the oldest supported and newest hardware.

To install beta software on your test devices, see [Installing and using Apple beta software](https://developer.apple.com/support/beta-software/).

## Test your app on physical and simulated devices

To find problems that customers might experience on the new operating system version, install the current release of your app on physical devices running the beta operating system. Download your app from the [App Store](https://www.apple.com/app-store/) or [TestFlight](https://developer.apple.com/testflight/).

Then test a build of your app using the beta SDK on simulated and physical devices running the beta operating system. For more information on configuring simulated devices, see [Device Hub](./device-hub.md).

## Send feedback to Apple

Reporting issues early and often throughout the beta release cycle provides the best chance for issue resolution before the Apple release candidate build.

To report feedback about a specific build, select the build in the sidebar of the Report navigator, and then choose Help > Provide Feedback. Xcode prepopulates the form with relevant information, details describing the build, and the system-generated logs and artifacts relevant to triaging issues related to builds. Enter additional information in the form and click Submit Report.

To report feedback that’s unrelated to a specific build, choose Help > Provide Feedback from anywhere in Xcode, or open [Feedback Assistant](https://developer.apple.com/bug-reporting/).

After you submit feedback, use the [Developer Forums](https://developer.apple.com/forums/) to discuss workarounds and solutions.  If you’re a member of the Apple Developer Program, you can also request developer tools support. For more information, see [Code-level support](https://developer.apple.com/support/technical/).

## See Also

### Testing
- [Testing a release build](./testing-a-release-build.md)
  Run your app in simulated user environments to discover and identify deployment errors.


---

*[View on Apple Developer](https://developer.apple.com/documentation/xcode/testing-your-app-on-beta-software)*
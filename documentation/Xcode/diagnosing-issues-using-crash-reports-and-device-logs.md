# Diagnosing issues using crash reports and device logs

**Framework**: Xcode

Use crash reports and device logs from the App Store, TestFlight, and your devices to debug app issues.

## Overview

Customers expect apps to be stable, free of bugs, and use system resources efficiently. The operating system helps you meet these expectations by collecting different log types you can use to diagnose issues in your app:

- Crash reports describe how your app terminated, and document the code running on each thread at the time of the crash.
- Jetsam event reports describe the system-memory conditions under which the operating system terminated an app.
- Device console logs contain detailed information on operations that occur in both the operating system and apps.

Distribution builds of your app, such as for the App Store, an enterprise environment, or a testing team, require you to use crash reports and device logs to diagnose issues encountered by your customers. Distribution builds don’t contain the necessary entitlements for debugging in Xcode.

### Address stability issues using crash reports

Crash reports are the most common type of log you’ll use when diagnosing an issue. When receiving crash reports for your app, use them to understand the stability problems the app is having. A crash report describes how your app terminated, and also contains the complete backtrace of each thread, which shows the code running at the time of the crash.

To debug a problem using a crash report:

1. [Build your app with symbol information](./building-your-app-to-include-debugging-information.md#Build-your-app-with-symbol-information) and retain the Xcode archive before distributing the app.
2. Retrieve a crash report for an issue from the Crashes organizer in Xcode, or directly from the device on which the crash occurred.
3. Convert the hexadecimal addresses into symbol names for your app, as described in [Adding identifiable symbol names to a crash report](./adding-identifiable-symbol-names-to-a-crash-report.md).
4. Determine if the crash fits any of the patterns in [Identifying the cause of common crashes](./identifying-the-cause-of-common-crashes.md). Consult [Analyzing a crash report](./analyzing-a-crash-report.md) and [Examining the fields in a crash report](./examining-the-fields-in-a-crash-report.md) for additional insight on the issue.
5. Update your code to fix the issue.
6. Add tests with the [XCTest](../XCTest/XCTest.md) framework to ensure the issue doesn’t reoccur in the future.

### Retrieve crash reports from TestFlight and the App Store

TestFlight and the App Store collect crash reports for every submitted version of your app. Use the Crashes organizer in Xcode to view crash reports from customers who share diagnostic and usage information. TestFlight testers automatically share crash reports with you, regardless of their device settings for sharing diagnostic and usage data. Crash reports automatically contain identifiable symbol information if you include symbol information when submitting a build. For more information, see [Building your app to include debugging information](./building-your-app-to-include-debugging-information.md).

The Crashes organizer doesn’t include watchdog events, invalid code-signature crashes, thermal events, or jetsam events. Retrieve those reports directly from a device.

### Retrieve crash reports from a device

If you have access to the device on which your app crashed, connect it to your Mac, click the Reports tab in Device Hub, and choose Crashes from the Inspector menu. For more information, see [Device Hub](./device-hub.md) and [Managing your simulated and physical devices in Device Hub](./managing-your-simulated-and-physical-devices-in-device-hub.md).

If you don’t have access to the device, ask the customer to send you the crash report. Crash reports from Apple Watch are available on the paired iPhone.

### Uncover memory inefficiencies using jetsam event reports

Ensure that your apps use memory efficiently. When an app on iOS, iPadOS, tvOS, visionOS, or watchOS uses memory inefficiently, less memory is available for other apps to remain in memory in the background. This lower available memory limits how quickly a user can switch between apps, because apps can’t resume from memory and must first complete a full app launch.

When the operating system experiences low-memory conditions, and requires more memory than is currently free, the device’s operating system can terminate apps to reclaim the memory they’re using. A jetsam event report describes the system-memory conditions under which the operating system terminated an app. The Crashes organizer doesn’t include jetsam event reports, so retrieve them directly from a device. For information on interpreting a jetsam event report, see [Identifying high-memory use with jetsam event reports](./identifying-high-memory-use-with-jetsam-event-reports.md).

Jetsam event reports don’t contain stack traces of executing threads in an app, but they do contain additional system information about memory use. When your app crashes due to memory pressure, see [Gathering information about memory use](./gathering-information-about-memory-use.md) to understand your app’s memory use patterns, and [Responding to low-memory warnings](./responding-to-low-memory-warnings.md) to learn when to lower your memory use.

### Diagnose problems using device console logs

Apple devices maintain a continuous in-memory transcript of operations in the operating system and individual apps. These logs can be reviewed after an issue occurs. Some issues, such as problems installing an app, can be diagnosed by reviewing the operating system logs using the Console app on macOS.

Add log messages for your app to the operating system’s log with the [Logging](../os/logging.md) framework. The logs you provide can contain additional grouping and labeling information to assist with tracing an issue from the original user action. This information is useful for diagnosing complex interactions, such as debugging the interaction between your app and one of its app extensions.

> ❗ **Important**: Don’t include privacy-sensitive information in your logs.

### Share crash reports to receive help

If you need assistance debugging a crash, include the complete, symbolicated crash report when you post to the [Developer Forums](https://developer.apple.com/forums/). To get a crash report from the Crashes organizer, Control-click the crash and choose Show in Finder. To find the `.crash` report inside, Control-click the `.xccrashpoint` document and choose Show Package Contents. For symbolication, see [Adding identifiable symbol names to a crash report](./adding-identifiable-symbol-names-to-a-crash-report.md).

If you have an `.ips` file, post that instead of a `.crash` file when available. If the forum doesn’t accept `.ips` files, change the extension to `.txt` before uploading. Always redact sensitive information, such as your app name and bundle ID, from shared crash reports.

## Topics

### Crash reports
- [Adding identifiable symbol names to a crash report](./adding-identifiable-symbol-names-to-a-crash-report.md)
  Replace hexadecimal addresses in a crash report with function names and line numbers that correspond to your app’s code.
- [Identifying the cause of common crashes](./identifying-the-cause-of-common-crashes.md)
  Find patterns in crash reports that identify common problems, and investigate the issue based on the pattern.
- [Analyzing a crash report](./analyzing-a-crash-report.md)
  Identify clues in a crash report that help you diagnose problems.
- [Examining the fields in a crash report](./examining-the-fields-in-a-crash-report.md)
  Understand the structure of a crash report and the information each field contains.
- [Interpreting the JSON format of a crash report](./interpreting-the-json-format-of-a-crash-report.md)
  Understand the structure and properties of the objects the system includes in the JSON of a crash report.
- [Understanding the exception types in a crash report](./understanding-the-exception-types-in-a-crash-report.md)
  Learn what the exception type tells you about why your app crashed.
### Device logs
- [Identifying high-memory use with jetsam event reports](./identifying-high-memory-use-with-jetsam-event-reports.md)
  Discover why the operating system terminated your app when available memory was low.
- [Logging](../os/logging.md)
  Capture telemetry from your app for debugging and performance analysis using the unified logging system.

## See Also

### Reports
- [Building your app to include debugging information](./building-your-app-to-include-debugging-information.md)
  Configure Xcode to produce the symbol information for debugging and crash reports.


---

*[View on Apple Developer](https://developer.apple.com/documentation/xcode/diagnosing-issues-using-crash-reports-and-device-logs)*
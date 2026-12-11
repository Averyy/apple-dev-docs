# Creating an archive of your app

**Framework**: Xcode  
**Role**: Article

Build an archive of your app that Xcode can package for distribution.

## Overview

Before you start distributing your app, you need to create an archive of your app. An *archive* is a build of your app, including debugging information, that Xcode stores in a bundle. When you distribute your app, Xcode repackages the archive’s contents for the distribution method you select.

## Create an archive

In the project window, choose a target and a run destination from the Scheme toolbar menu. Choose Product > Archive to build the target. Xcode displays the archive in the Archives organizer.

![A screenshot of the Archives organizer showing a selected archive and the Distribute App button.](https://developer.apple.com/tutorials/images/com.apple.Xcode/creating-an-archive-of-your-app@2x.png)

If you choose a simulator as the run destination, Xcode builds an archive matching the build-only device type for that simulator.

For an app built with Mac Catalyst, create separate archives for the iPad and Mac Catalyst builds. When creating the archive for the Mac Catalyst build, choose the run destination that includes Mac Catalyst in its name.

For an app built with Designed for iPad, create a single archive using iPad as the run destination or any run destination that includes Designed for iPad in its name. These run destinations produce the same archive.

## Manage archives in the Organizer

View the archives for apps in the Archives organizer. Choose Window > Organizer, choose your app from the pop-up menu at the top of the sidebar, and click Archives in the sidebar under Products. Xcode displays the archives for the app in the detail area on the right.

## See Also

### Essentials
- [Joining the Apple Developer Program](./joining-the-apple-developer-program.md)
  Enroll in the Apple Developer Program to distribute your app and add capabilities.
- [Preparing your app for distribution](./preparing-your-app-for-distribution.md)
  Configure the information property list and add icons before you distribute your app.
- [Changing the bundle identifier](./changing-the-bundle-identifier.md)
  Modify your app’s bundle identifier and update it anywhere it appears.


---

*[View on Apple Developer](https://developer.apple.com/documentation/xcode/creating-an-archive-of-your-app)*
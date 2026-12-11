# Creating a multiplatform binary framework bundle

**Framework**: Xcode  
**Role**: Article

Combine variants of a binary framework or library into an XCFramework bundle that supports multiple platforms.

## Overview

You can use the XCFrameworks format to distribute binary libraries to developers. An XCFramework bundle, or *artifact*, is a binary package that includes the frameworks and libraries necessary to build for multiple platforms (iOS, iPadOS, macOS, tvOS, visionOS, watchOS, and DriverKit), including simulator builds. The frameworks can be static or dynamic and also include headers.

To distribute code in binary form for use in other projects, include an XCFramework bundle inside a Swift package. For more information, see [Distributing binary frameworks as Swift packages](./distributing-binary-frameworks-as-swift-packages.md).

> **Related sessions from WWDC19**: Session 416: [Binary Frameworks in Swift](https://developer.apple.com/videos/play/wwdc2019/416)

## Set up the project

To set up your project for creating an XCFramework, ensure your Xcode project has a scheme that builds only the framework target and its dependencies.

Configure these build settings on your target:

- Set the [Build Libraries for Distribution](./build-settings-reference.md#Build-Libraries-for-Distribution) build setting to Yes. For Swift, this enables library evolution and generation of a module interface file.
- Set the [Skip Install](./build-settings-reference.md#Skip-Install) build setting to No. If you enable Skip Install, the built products aren‘t included in the archives.
- Leave the [Architectures](./build-settings-reference.md#Architectures) build setting unset. The predefined value configures the target to build a universal binary for all the possible architectures the target platform uses.

For more information, see [Customizing the build schemes for a project](./customizing-the-build-schemes-for-a-project.md) and [Configuring the build settings of a target](./configuring-the-build-settings-of-a-target.md).

## Create archives for frameworks or libraries

Create an archive of your framework or library for each platform you wish to support by entering `xcodebuild` in Terminal using the `archive` build action.

For example, archive a framework for the iOS platform:

```
xcodebuild archive 
    -project MyFramework.xcodeproj
    -scheme MyFramework
    -destination "generic/platform=iOS"
    -archivePath "archives/MyFramework"
```

The system determines the architectures and SDK according to build settings when running the command with the `-destination` option. Avoid common errors by using `-destination` rather than `-arch` and `-sdk` options.

To build an archive for a different platform, change the value of the `-destination` option. For example, to create an archive of an iOS simulator build, pass `"generic/platform=iOS Simulator"` instead.

An XCFramework can contain versions of your framework built for macOS with and without Mac Catalyst. To generate an archive for the Mac Catalyst variant, add the variant type to the `-destination` option as in `"generic/platform=macOS,variant=Mac Catalyst"`.

To see a list of all the command options, enter `xcodebuild` with the `-help` option.

> **Note**: Support all the possible architectures a platform uses in your XCFramework. Rebuild your frameworks and libraries to keep your XCFramework binaries current with new architectures. To show the architectures a binary supports, see [Determine the architectures a binary supports](./creating-a-multiplatform-binary-framework-bundle.md#Determine-the-architectures-a-binary-supports).

## Generate the XCFramework bundle

To package the built content of a given framework or library for multiple platforms and variants into a single XCFramework bundle, enter `xcodebuild` with the `-create-xcframework` option in Terminal.

For example, create an XCFramework with variants for iOS, iOS simulators, macOS, and Mac Catalyst:

```
xcodebuild -create-xcframework
    -archive archives/MyFramework-iOS.xcarchive -framework MyFramework.framework
    -archive archives/MyFramework-iOS_Simulator.xcarchive -framework MyFramework.framework
    -archive archives/MyFramework-macOS.xcarchive -framework MyFramework.framework
    -archive archives/MyFramework-Mac_Catalyst.xcarchive -framework MyFramework.framework
    -output xcframeworks/MyFramework.xcframework
```

To include a static library file (`.a` file), replace the `-framework` option with `-library` option.

If you want to include content outside of an archive, provide paths for the `-framework` or `-library` options and include paths to headers using the `-headers` option.

```
xcodebuild -create-xcframework
    -library products/iOS/usr/local/lib/libMyLibrary.a -headers products/iOS/usr/local/include
    -library products/iOS_Simulator/usr/local/lib/libMyLibrary.a -headers products/iOS/usr/local/include
    -library products/macOS/usr/local/lib/libMyLibrary.a -headers products/macOS/usr/local/include
    -library products/Mac\ Catalyst/usr/local/lib/libMyLibrary.a -headers products/Mac\ Catalyst/usr/local/include
    -output xcframeworks/MyLibrary.xcframework
```

To see all the options for creating XCFramework bundles, enter:

```
xcodebuild -create-xcframework -help
```

## Sign the XCFramework bundle

Signing your XCFramework using your code signing identity informs developers who use your framework that it came from you and that it hasn’t been tampered with since you added the signature. To sign your framework, enter the following command in Terminal:

```
% codesign --timestamp -s <identity> xcframeworks/MyLibrary.xcframework
```

For more information on the `codesign` tool, see the [codesign](x-man-page://1/codesign) man (manual) page. For more information on managing certificates, see [Certificates overview](https://developer.apple.com/help/account/certificates/certificates-overview) in  Developer Account Help.

## Avoid issues when using alternate build systems

When using an alternative build system, common for open source projects, follow a similar process to compile the source code into static library files, using one binary per platform, or *destination*. Use the files to create the XCFramework.

- For each library and each platform, build a binary static library file (`.a` file) that includes slices for all the possible architectures the platform uses.
- Specify the path to each of the binaries you create by entering `xcodebuild -create-xcframework` to generate the XCFramework.

Avoid wrapping a static library in a `.framework` bundle and omitting the `.a` extension. Use the `-library` option to create an XCFramework with a static library. For more information, see [Generate the XCFramework bundle](./creating-a-multiplatform-binary-framework-bundle.md#Generate-the-XCFramework-bundle).

Avoid using tools such as `lipo` to combine architecture slices built for iOS and iOS simulators into a single binary. The static library files for iOS and iOS simulators must remain separate. For an XCFramework that supports iOS and iOS simulators, you produce at least two binary static library files. The binary iOS devices use is built for the `arm64` architecture. The universal binary for simulators includes slices for the `x86_64` and `arm64` architectures for Apple silicon.

Avoid using dynamic library files (`.dylib` files) for dynamic linking. An XCFramework bundle can include dynamic library files, but only macOS supports these libraries for dynamic linking. Dynamic linking on iOS, iPadOS, tvOS, visionOS, and watchOS requires the XCFramework bundle to contain `.framework` bundles.

If you have further questions about compiling the library to meet these goals, contact the library vendor’s support team.

## Determine the architectures a binary supports

Projects that link to your XCFramework require that it contains universal binaries covering the architectures each platform builds for.

To determine the architectures an existing binary includes, enter `file` with the path to the binary in Terminal.

```
file <PathToFramework>/<FrameworkName>.framework/<FrameworkName>
```

```
file <PathToLibrary>/libMyLibrary.a
```

## See Also

### Frameworks
- [Creating a static framework](./creating-a-static-framework.md)
  Configure your project to build a new static framework.
- [Identifying and addressing framework module issues](./identifying-and-addressing-framework-module-issues.md)
  Detect and fix common problems found in framework modules with the module verifier.


---

*[View on Apple Developer](https://developer.apple.com/documentation/xcode/creating-a-multiplatform-binary-framework-bundle)*
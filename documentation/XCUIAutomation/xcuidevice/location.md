# location

**Framework**: XCUIAutomation  
**Kind**: property  
**Role**: Instance Property

The proxy location a test uses to simulate longitude, latitude, and course information for the device.

**Availability**:
- iOS 16.4+
- iPadOS 16.4+
- Mac Catalyst 16.4+
- macOS 13.3+
- tvOS 16.4+
- visionOS 1.0+
- watchOS 9.4+
- Xcode 16.3+

## Declaration

```swift
var location: XCUILocation? { get set }
```

```objc
@property (nonatomic, strong, nullable) XCUILocation * location;
```

## Discussion

Use this property to provide a proxy location to simulate longitude, latitude, and course information for the device. If you don’t provide a proxy location, a test uses the physical location of the device that [Core Location](../../CoreLocation/CoreLocation.md) provides. The example below sets the device’s proxy location:

```swift
// A device location that wraps a CLLocation object from Core Location.
let location = XCUILocation(location: CLLocation(
      latitude: 37.050835,
      longitude: -122.070831))

// Sets the device's proxy location.
XCUIDevice.shared.location = location
```

Set the property in your test suite’s initializer, or in [`setUp()`](../../XCTest/xctest-page/setup%28%29.md) if you use XCTest, to set a proxy location for all the tests in that suite.

## See Also

### Rotating and changing location
- [var orientation: UIDeviceOrientation](./orientation.md)
  The orientation of the device.
- [class XCUILocation](../xcuilocation.md)
  A proxy that simulates a device’s location in terms of its longitude, latitude, and course information.


---

*[View on Apple Developer](https://developer.apple.com/documentation/xcuiautomation/xcuidevice/location)*
# stopBrowseForCommissionables()

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Stop scanning for commissionable devices.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+
- Mac Catalyst 17.0+
- macOS 14.0+
- tvOS 17.0+
- visionOS 1.0+
- watchOS 10.0+

## Declaration

```swift
func stopBrowseForCommissionables() -> Bool
```

```objc
- (BOOL) stopBrowseForCommissionables;
```

## Discussion

This method will fail if the controller factory is not running or the browse has not been started.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontroller/stopbrowseforcommissionables())*
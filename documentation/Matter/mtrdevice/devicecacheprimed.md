# deviceCachePrimed

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

Is the device cache primed for this device?

**Availability**:
- iOS 17.6+
- iPadOS 17.6+
- Mac Catalyst 17.6+
- macOS 14.6+
- tvOS 17.6+
- visionOS 1.0+
- watchOS 10.6+

## Declaration

```swift
var deviceCachePrimed: Bool { get }
```

```objc
@property (readonly) BOOL deviceCachePrimed;
```

## Discussion

This will be true after the deviceCachePrimed: delegate callback has been called, false if not.

Please note if you have a storage delegate implemented, the cache is then stored persistently, so the delegate would then only be called once, ever - and this property would basically always be true if a subscription has ever been established at any point in the past.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevice/devicecacheprimed)*
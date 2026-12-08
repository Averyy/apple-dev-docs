# deviceCachePrimed(_:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Notifies delegate when the device attribute cache has been primed with initial configuration data of the device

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
optional func deviceCachePrimed(_ device: MTRDevice)
```

```objc
- (void) deviceCachePrimed:(MTRDevice *) device;
```

## Discussion

This is called when the MTRDevice object goes from not knowing the device to having cached the first attribute reports that include basic mandatory information, e.g. Descriptor clusters.

The intention is that after this is called, the client should be able to call read for mandatory attributes and likely expect non-nil values.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicedelegate/devicecacheprimed(_:))*
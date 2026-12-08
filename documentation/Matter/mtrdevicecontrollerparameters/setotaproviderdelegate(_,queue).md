# setOTAProviderDelegate(_:queue:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Set an MTROTAProviderDelegate to call (on the provided queue).  Only needs to be called if this controller should be able to handle OTA for devices.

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
func setOTAProviderDelegate(_ otaProviderDelegate: any MTROTAProviderDelegate, queue: dispatch_queue_t)
```

```objc
- (void) setOTAProviderDelegate:(id<MTROTAProviderDelegate>) otaProviderDelegate queue:(dispatch_queue_t) queue;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerparameters/setotaproviderdelegate(_:queue:))*
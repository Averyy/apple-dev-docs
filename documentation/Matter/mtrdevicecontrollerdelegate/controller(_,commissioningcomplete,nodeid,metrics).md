# controller(_:commissioningComplete:nodeID:metrics:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Notify the delegate when commissioning is completed.

**Availability**:
- iOS 17.6+ - Deprecated in 27.0
- iPadOS 17.6+ - Deprecated in 27.0
- Mac Catalyst 17.6+ - Deprecated in 27.0
- macOS 14.6+ - Deprecated in 27.0
- tvOS 17.6+ - Deprecated in 27.0
- visionOS 1.0+ - Deprecated in 27.0
- watchOS 10.6+ - Deprecated in 27.0

## Declaration

```swift
optional func controller(_ controller: MTRDeviceController, commissioningComplete error: (any Error)?, nodeID: NSNumber?, metrics: MTRMetrics)
```

```objc
- (void) controller:(MTRDeviceController *) controller commissioningComplete:(NSError *) error nodeID:(NSNumber *) nodeID metrics:(MTRMetrics *) metrics;
```

## Discussion

Exactly one of error and nodeID will be nil.

If nodeID is not nil, then it represents the node id the node was assigned, as encoded in its operational certificate.

The metrics object contains information corresponding to the commissioning session.

This selector will not be used if controller:commissioningComplete:nodeID:metrics:context: is supported.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerdelegate/controller(_:commissioningcomplete:nodeid:metrics:))*
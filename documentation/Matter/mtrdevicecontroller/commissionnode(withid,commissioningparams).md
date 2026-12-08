# commissionNode(withID:commissioningParams:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Commission the node with the given node ID.  The node ID must match the node ID that was used to set up the commissioning session.

**Availability**:
- iOS 16.4+
- iPadOS 16.4+
- Mac Catalyst 16.4+
- macOS 13.3+
- tvOS 16.4+
- visionOS 1.0+
- watchOS 9.4+

## Declaration

```swift
func commissionNode(withID nodeID: NSNumber, commissioningParams: MTRCommissioningParameters) throws
```

```objc
- (BOOL) commissionNodeWithID:(NSNumber *) nodeID commissioningParams:(MTRCommissioningParameters *) commissioningParams error:(NSError **) error;
```

## Mentions

- [Onboarding a Matter device](../onboarding-a-matter-device.md)

## Discussion

NOTE: The forceWiFiScan and forceThreadScan properties of MTRCommissioningParameters are ignored by this API.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontroller/commissionnode(withid:commissioningparams:))*
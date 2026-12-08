# deviceBeingCommissioned(withNodeID:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Get an MTRBaseDevice for a commissioning session that was set up for the given node ID.  Returns nil if no such commissioning session is available.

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
func deviceBeingCommissioned(withNodeID nodeID: NSNumber) throws -> MTRBaseDevice
```

```objc
- (MTRBaseDevice *) deviceBeingCommissionedWithNodeID:(NSNumber *) nodeID error:(NSError **) error;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontroller/devicebeingcommissioned(withnodeid:))*
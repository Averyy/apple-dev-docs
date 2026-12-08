# cancelCommissioning(forNodeID:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Cancel commissioning for the given node id.  This will shut down any existing commissioning session for that node id.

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
func cancelCommissioning(forNodeID nodeID: NSNumber) throws
```

```objc
- (BOOL) cancelCommissioningForNodeID:(NSNumber *) nodeID error:(NSError **) error;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontroller/cancelcommissioning(fornodeid:))*
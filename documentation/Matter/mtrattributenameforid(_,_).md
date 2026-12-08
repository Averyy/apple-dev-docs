# MTRAttributeNameForID(_:_:)

**Framework**: Matter  
**Kind**: func  
**Role**: Function

Resolve Matter attribute IDs into a descriptive string.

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
func MTRAttributeNameForID(_ clusterID: MTRClusterIDType, _ attributeID: MTRAttributeIDType) -> String!
```

```c
extern NSString *MTRAttributeNameForID(MTRClusterIDType clusterID, MTRAttributeIDType attributeID);
```

## Discussion

For unknown IDs, a string ‘<Unknown clusterID %d>’ (if the cluster ID is not known) or ‘<Unknown attributeID %d>’ (if the cluster ID is known but the attribute ID is not known) will be returned.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrattributenameforid(_:_:))*
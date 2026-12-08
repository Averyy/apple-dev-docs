# MTRClusterNameForID(_:)

**Framework**: Matter  
**Kind**: func  
**Role**: Function

Resolve Matter cluster IDs into a descriptive string.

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
func MTRClusterNameForID(_ clusterID: MTRClusterIDType) -> String!
```

```c
extern NSString *MTRClusterNameForID(MTRClusterIDType clusterID);
```

## Discussion

For unknown IDs, a string ‘<Unknown clusterID %d>’ will be returned.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrclusternameforid(_:))*
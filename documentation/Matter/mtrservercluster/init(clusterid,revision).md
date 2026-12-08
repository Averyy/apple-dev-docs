# init(clusterID:revision:)

**Framework**: Matter  
**Kind**: init  
**Role**: Initializer

The provided clusterID must not be MTRClusterIDTypeDescriptorID; see newDescriptorCluster.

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
init?(clusterID: NSNumber, revision: NSNumber)
```

```objc
- (instancetype) initWithClusterID:(NSNumber *) clusterID revision:(NSNumber *) revision;
```

## Discussion

Otherwise, it must be a valid cluster identifier.  That means:

- In the range 0-0x7FFF for standard clusters.
- In the range 0xVVVVFC00-0xVVVVFFFE for vendor-specific clusters, where VVVV is the vendor identifier.

The provided revision must be in the range 1-65535.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrservercluster/init(clusterid:revision:))*
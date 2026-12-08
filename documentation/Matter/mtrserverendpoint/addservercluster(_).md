# addServerCluster(_:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Add a server cluster to the endpoint.  This can only be done before the endpoint has been added to a controller.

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
func addServerCluster(_ serverCluster: MTRServerCluster) -> Bool
```

```objc
- (BOOL) addServerCluster:(MTRServerCluster *) serverCluster;
```

## Discussion

The cluster must not have the same cluster ID as another cluster on this endpoint.

The cluster must not already be added to another endpoint.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrserverendpoint/addservercluster(_:))*
# readAttributes(withEndpointID:clusterID:attributeID:params:queue:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Reads attributes from the device.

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
func readAttributes(withEndpointID endpointID: NSNumber?, clusterID: NSNumber?, attributeID: NSNumber?, params: MTRReadParams?, queue: dispatch_queue_t, completion: @escaping @Sendable ([[String : Any]]?, (any Error)?) -> Void)
```

```swift
func readAttributes(withEndpointID endpointID: NSNumber?, clusterID: NSNumber?, attributeID: NSNumber?, params: MTRReadParams?, queue: dispatch_queue_t) async throws -> [[String : Any]]
```

```objc
- (void) readAttributesWithEndpointID:(NSNumber *) endpointID clusterID:(NSNumber *) clusterID attributeID:(NSNumber *) attributeID params:(MTRReadParams *) params queue:(dispatch_queue_t) queue completion:(MTRDeviceResponseHandler) completion;
```

## Discussion

Nil values for endpointID, clusterID, attributeID indicate wildcards (e.g. nil attributeID means “read all the attributes from the endpoint(s) and cluster(s) that match endpointID/clusterID”).

If all of endpointID, clusterID, attributeID are non-nil, a single attribute will be read.

If all of endpointID, clusterID, attributeID are nil, all attributes on the device will be read.

A non-nil attributeID along with a nil clusterID will only succeed if the attribute ID is for a global attribute that applies to all clusters.

The completion will be called with an error if the entire read interaction fails. Otherwise it will be called with values, which may be empty (e.g. if no paths matched the wildcard) or may include per-path errors if particular paths failed.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbasedevice/readattributes(withendpointid:clusterid:attributeid:params:queue:completion:))*
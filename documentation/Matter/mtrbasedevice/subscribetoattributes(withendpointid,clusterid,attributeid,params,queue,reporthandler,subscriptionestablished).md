# subscribeToAttributes(withEndpointID:clusterID:attributeID:params:queue:reportHandler:subscriptionEstablished:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Subscribes to the specified attributes on the device.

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
func subscribeToAttributes(withEndpointID endpointID: NSNumber?, clusterID: NSNumber?, attributeID: NSNumber?, params: MTRSubscribeParams?, queue: dispatch_queue_t, reportHandler: @escaping MTRDeviceResponseHandler, subscriptionEstablished: MTRSubscriptionEstablishedHandler? = nil)
```

```objc
- (void) subscribeToAttributesWithEndpointID:(NSNumber *) endpointID clusterID:(NSNumber *) clusterID attributeID:(NSNumber *) attributeID params:(MTRSubscribeParams *) params queue:(dispatch_queue_t) queue reportHandler:(MTRDeviceResponseHandler) reportHandler subscriptionEstablished:(MTRSubscriptionEstablishedHandler) subscriptionEstablished;
```

## Discussion

Nil values for endpointID, clusterID, attributeID indicate wildcards (e.g. nil attributeID means “subscribe to all the attributes from the endpoint(s) and cluster(s) that match endpointID/clusterID”).

If all of endpointID, clusterID, attributeID are non-nil, a single attribute will be subscribed to.

If all of endpointID, clusterID, attributeID are nil, all attributes on the device will be subscribed to.

A non-nil attributeID along with a nil clusterID will only succeed if the attribute ID is for a global attribute that applies to all clusters.

The reportHandler will be called with an error if the subscription fails entirely.

The reportHandler will be called with arrays of response-value dictionaries (which may be data or errors) as path-specific data is received.

subscriptionEstablished will be called when the subscription is first successfully established (after the initial set of data reports has been delivered to reportHandler).  If params allow automatic resubscription, it will be called any time resubscription succeeds.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbasedevice/subscribetoattributes(withendpointid:clusterid:attributeid:params:queue:reporthandler:subscriptionestablished:))*
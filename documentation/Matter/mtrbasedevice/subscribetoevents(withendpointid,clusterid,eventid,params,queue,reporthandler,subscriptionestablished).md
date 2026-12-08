# subscribeToEvents(withEndpointID:clusterID:eventID:params:queue:reportHandler:subscriptionEstablished:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Subscribes to the specified events on the device.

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
func subscribeToEvents(withEndpointID endpointID: NSNumber?, clusterID: NSNumber?, eventID: NSNumber?, params: MTRSubscribeParams?, queue: dispatch_queue_t, reportHandler: @escaping MTRDeviceResponseHandler, subscriptionEstablished: MTRSubscriptionEstablishedHandler? = nil)
```

```objc
- (void) subscribeToEventsWithEndpointID:(NSNumber *) endpointID clusterID:(NSNumber *) clusterID eventID:(NSNumber *) eventID params:(MTRSubscribeParams *) params queue:(dispatch_queue_t) queue reportHandler:(MTRDeviceResponseHandler) reportHandler subscriptionEstablished:(MTRSubscriptionEstablishedHandler) subscriptionEstablished;
```

## Discussion

Nil values for endpointID, clusterID, eventID indicate wildcards (e.g. nil eventID means “subscribe to all the events from the endpoint(s) and cluster(s) that match endpointID/clusterID”).

If all of endpointID, clusterID, eventID are non-nil, a single event will be subscribed to.

If all of endpointID, clusterID, eventID are nil, all events on the device will be subscribed to.

The reportHandler will be called with an error if the subscription fails entirely.

The reportHandler will be called with arrays of response-value dictionaries (which may be data or errors) as path-specific data is received.

subscriptionEstablished will be called when the subscription is first successfully established (after the initial set of data reports has been delivered to reportHandler).  If params allow automatic resubscription, it will be called any time resubscription succeeds.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbasedevice/subscribetoevents(withendpointid:clusterid:eventid:params:queue:reporthandler:subscriptionestablished:))*
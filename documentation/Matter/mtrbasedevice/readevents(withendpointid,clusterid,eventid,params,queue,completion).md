# readEvents(withEndpointID:clusterID:eventID:params:queue:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Reads events from the device.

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
func readEvents(withEndpointID endpointID: NSNumber?, clusterID: NSNumber?, eventID: NSNumber?, params: MTRReadParams?, queue: dispatch_queue_t, completion: @escaping @Sendable ([[String : Any]]?, (any Error)?) -> Void)
```

```swift
func readEvents(withEndpointID endpointID: NSNumber?, clusterID: NSNumber?, eventID: NSNumber?, params: MTRReadParams?, queue: dispatch_queue_t) async throws -> [[String : Any]]
```

```objc
- (void) readEventsWithEndpointID:(NSNumber *) endpointID clusterID:(NSNumber *) clusterID eventID:(NSNumber *) eventID params:(MTRReadParams *) params queue:(dispatch_queue_t) queue completion:(MTRDeviceResponseHandler) completion;
```

## Discussion

Nil values for endpointID, clusterID, eventID indicate wildcards (e.g. nil eventID means “read all the events from the endpoint(s) and cluster(s) that match endpointID/clusterID”).

If all of endpointID, clusterID, eventID are non-nil, all the matching instances of a single event will be read.

If all of endpointID, clusterID, eventID are nil, all events on the device will be read.

The completion will be called with an error if the entire read interaction fails. Otherwise it will be called with values, which may be empty (e.g. if no paths matched the wildcard) or may include per-path errors if particular paths failed.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbasedevice/readevents(withendpointid:clusterid:eventid:params:queue:completion:))*
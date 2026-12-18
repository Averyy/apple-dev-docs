# writeAttribute(withEndpointID:clusterID:attributeID:value:timedWriteTimeout:queue:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Writes a value to the attribute at the specified attribute path.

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
func writeAttribute(withEndpointID endpointID: NSNumber, clusterID: NSNumber, attributeID: NSNumber, value: Any, timedWriteTimeout timeoutMs: NSNumber?, queue: dispatch_queue_t, completion: @escaping @Sendable ([[String : Any]]?, (any Error)?) -> Void)
```

```swift
func writeAttribute(withEndpointID endpointID: NSNumber, clusterID: NSNumber, attributeID: NSNumber, value: Any, timedWriteTimeout timeoutMs: NSNumber?, queue: dispatch_queue_t) async throws -> [[String : Any]]
```

```objc
- (void) writeAttributeWithEndpointID:(NSNumber *) endpointID clusterID:(NSNumber *) clusterID attributeID:(NSNumber *) attributeID value:(id) value timedWriteTimeout:(NSNumber *) timeoutMs queue:(dispatch_queue_t) queue completion:(MTRDeviceResponseHandler) completion;
```

## Discussion

The method turns a path-specific error status into an error that it passes to `completion`, so it passes values only when the write succeeds. In that case, the values have the format that `MTRDeviceResponseHandler` documents: an array with a single element, which is a dictionary with an `MTRAttributePathKey` entry whose value is the attribute path that the method successfully wrote to.

## Parameters

- `endpointID`: The ID of the endpoint in the attribute path.
- `clusterID`: The ID of the cluster in the attribute path.
- `attributeID`: The ID of the attribute in the attribute path.
- `value`: A data-value `NSDictionary` object, as described in `MTRDeviceResponseHandler`.
- `timeoutMs`: The timeout, in milliseconds, for a timed write, or `nil`.
- `queue`: The queue on which the method calls `completion`.
- `completion`: A handler that the method calls with either the response values or an error.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbasedevice/writeattribute(withendpointid:clusterid:attributeid:value:timedwritetimeout:queue:completion:))*
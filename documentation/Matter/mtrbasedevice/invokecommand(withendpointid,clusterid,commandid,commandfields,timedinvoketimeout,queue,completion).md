# invokeCommand(withEndpointID:clusterID:commandID:commandFields:timedInvokeTimeout:queue:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Invokes a command at the specified command path.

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
func invokeCommand(withEndpointID endpointID: NSNumber, clusterID: NSNumber, commandID: NSNumber, commandFields: Any, timedInvokeTimeout timeoutMs: NSNumber?, queue: dispatch_queue_t, completion: @escaping @Sendable ([[String : Any]]?, (any Error)?) -> Void)
```

```swift
func invokeCommand(withEndpointID endpointID: NSNumber, clusterID: NSNumber, commandID: NSNumber, commandFields: Any, timedInvokeTimeout timeoutMs: NSNumber?, queue: dispatch_queue_t) async throws -> [[String : Any]]
```

```objc
- (void) invokeCommandWithEndpointID:(NSNumber *) endpointID clusterID:(NSNumber *) clusterID commandID:(NSNumber *) commandID commandFields:(id) commandFields timedInvokeTimeout:(NSNumber *) timeoutMs queue:(dispatch_queue_t) queue completion:(MTRDeviceResponseHandler) completion;
```

## Parameters

- `endpointID`: The ID of the endpoint in the command path.
- `clusterID`: The ID of the cluster in the command path.
- `commandID`: The ID of the command in the command path.
- `commandFields`: The command fields, as a data-value `NSDictionary` object in the format that `MTRDeviceResponseHandler` describes. The object must represent a structure; that is, its `MTRTypeKey` key must have the value `MTRStructureValueType`.
- `timeoutMs`: The timeout, in milliseconds, for a timed invoke, or `nil`.
- `queue`: The queue on which the method calls `completion`.
- `completion`: A handler that the method calls with either the response values or an error. If the command invocation returns a path-specific error status, the method passes it to `completion` as an error, so it passes values only when the command succeeds.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbasedevice/invokecommand(withendpointid:clusterid:commandid:commandfields:timedinvoketimeout:queue:completion:))*
# invokeCommand(withEndpointID:clusterID:commandID:commandFields:expectedValues:expectedValueInterval:queue:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Invokes a command at the specified command path.

**Availability**:
- iOS 17.4+
- iPadOS 17.4+
- Mac Catalyst 17.4+
- macOS 14.4+
- tvOS 17.4+
- visionOS 1.1+
- watchOS 10.4+

## Declaration

```swift
func invokeCommand(withEndpointID endpointID: NSNumber, clusterID: NSNumber, commandID: NSNumber, commandFields: [String : Any]?, expectedValues: [[String : Any]]?, expectedValueInterval: NSNumber?, queue: dispatch_queue_t, completion: @escaping @Sendable ([[String : Any]]?, (any Error)?) -> Void)
```

```swift
func invokeCommand(withEndpointID endpointID: NSNumber, clusterID: NSNumber, commandID: NSNumber, commandFields: [String : Any]?, expectedValues: [[String : Any]]?, expectedValueInterval: NSNumber?, queue: dispatch_queue_t) async throws -> [[String : Any]]
```

```objc
- (void) invokeCommandWithEndpointID:(NSNumber *) endpointID clusterID:(NSNumber *) clusterID commandID:(NSNumber *) commandID commandFields:(NSDictionary<NSString *,id> *) commandFields expectedValues:(NSArray<NSDictionary<NSString *,id> *> *) expectedValues expectedValueInterval:(NSNumber *) expectedValueInterval queue:(dispatch_queue_t) queue completion:(MTRDeviceResponseHandler) completion;
```

## Discussion

If `commandFields` is `nil`, the method treats it as a structure with no fields.

Pass either both `expectedValues` and `expectedValueInterval` as `nil`, or both as non-`nil`; otherwise, the method ignores both.

If the method passes values, the array length is 1 and the single response value in it has an `MTRCommandPathKey`. If the command response is just a success status, the response value has no `MTRDataKey`. If the command response has data fields, the response value has an `MTRDataKey` whose value is of type `MTRStructureValueType` and describes the response payload.

## Parameters

- `endpointID`: The ID of the endpoint that contains the cluster.
- `clusterID`: The ID of the cluster that defines the command.
- `commandID`: The ID of the command to invoke.
- `commandFields`: The command fields. If not `nil`, the object must be a data-value `NSDictionary` object as described in the `MTRDeviceResponseHandler` documentation. The value must be a structure; that is, the `NSDictionary` `MTRTypeKey` key must have the value `MTRStructureValueType`.
- `expectedValues`: The expected values of the attributes that the command affects, if any. Each dictionary in this array must be a response-value dictionary as described in the `MTRDeviceResponseHandler` documentation, and each one must have an `MTRAttributePathKey`. If you provide these, reads of the relevant attributes return the provided values until one of the following happens:

  1. Something, such as another invoke or a write, sets different expected values.
  2. `expectedValueInterval` elapses without the device reporting the attributes changing their values to the expected values.
  3. The command invoke fails.
  4. The device reports some other values for these attributes.
- `expectedValueInterval`: The maximum interval, in milliseconds, during which reads of the attributes that have expected values provided return the expected values. If the value is less than 1, the method ignores both this value and `expectedValues`. If this value is greater than `UINT32_MAX`, the method clamps it to `UINT32_MAX`.
- `queue`: The queue on which to call `completion`.
- `completion`: A handler that the method calls with either the response values or an error. If the command invocation returns a path-specific error status, the method passes it to `completion` as an error, so it passes values only when the command succeeds.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevice/invokecommand(withendpointid:clusterid:commandid:commandfields:expectedvalues:expectedvalueinterval:queue:completion:))*
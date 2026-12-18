# handleBDXQuery(forNodeID:controller:blockSize:blockIndex:bytesToSkip:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Tells the delegate that a node sent a Bulk Data Exchange (BDX) Query message.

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
optional func handleBDXQuery(forNodeID nodeID: NSNumber, controller: MTRDeviceController, blockSize: NSNumber, blockIndex: NSNumber, bytesToSkip: NSNumber, completion: @escaping @Sendable (Data?, Bool) -> Void)
```

```swift
optional func handleBDXQuery(forNodeID nodeID: NSNumber, controller: MTRDeviceController, blockSize: NSNumber, blockIndex: NSNumber, bytesToSkip: NSNumber) async -> (Data?, Bool)
```

```objc
- (void) handleBDXQueryForNodeID:(NSNumber *) nodeID controller:(MTRDeviceController *) controller blockSize:(NSNumber *) blockSize blockIndex:(NSNumber *) blockIndex bytesToSkip:(NSNumber *) bytesToSkip completion:(void (^)(NSData *data, BOOL isEOF)) completion;
```

## Discussion

The `controller` parameter identifies the fabric the node is on, and `nodeID` identifies the node within that fabric.

Pass data of `blockSize` bytes to the completion, unless it is the last block of data. In that case, the data can be smaller than `blockSize`. Pass `true` for the end-of-file Boolean argument of `completion`.

## Parameters

- `nodeID`: The ID of the node that sent the request.
- `controller`: The controller for the fabric that the node is on.
- `blockSize`: The size, in bytes, of the block of data to return.
- `blockIndex`: The index of the requested block.
- `bytesToSkip`: The number of bytes to skip when returning the data.
- `completion`: A handler that you call with the data for the block, and a Boolean value that is `true` when the block is the last one.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrotaproviderdelegate/handlebdxquery(fornodeid:controller:blocksize:blockindex:bytestoskip:completion:))*
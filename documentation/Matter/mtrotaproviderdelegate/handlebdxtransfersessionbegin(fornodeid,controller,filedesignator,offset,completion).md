# handleBDXTransferSessionBegin(forNodeID:controller:fileDesignator:offset:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Tells the delegate that a Bulk Data Exchange (BDX) transfer session begins for a node.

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
optional func handleBDXTransferSessionBegin(forNodeID nodeID: NSNumber, controller: MTRDeviceController, fileDesignator: String, offset: NSNumber, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
optional func handleBDXTransferSessionBegin(forNodeID nodeID: NSNumber, controller: MTRDeviceController, fileDesignator: String, offset: NSNumber) async throws
```

```objc
- (void) handleBDXTransferSessionBeginForNodeID:(NSNumber *) nodeID controller:(MTRDeviceController *) controller fileDesignator:(NSString *) fileDesignator offset:(NSNumber *) offset completion:(MTRStatusCompletion) completion;
```

## Discussion

The `controller` parameter identifies the fabric the node is on, and `nodeID` identifies the node within that fabric.

## Parameters

- `nodeID`: The ID of the node that sent the request.
- `controller`: The controller for the fabric that the node is on.
- `fileDesignator`: The file designator of the image that the node transfers. It is the same designator that you return in `imageURI` from your query-image handler.
- `offset`: The offset into the file at which the transfer begins.
- `completion`: A handler that you call with an error if the transfer cannot start, or with `nil` if it can.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrotaproviderdelegate/handlebdxtransfersessionbegin(fornodeid:controller:filedesignator:offset:completion:))*
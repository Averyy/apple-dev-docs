# init(device:endpointID:queue:)

**Framework**: Matter  
**Kind**: init  
**Role**: Initializer

For all instance methods that take a completion (i.e. command invocations), the completion will be called on the provided queue.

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
init?(device: MTRDevice, endpointID: NSNumber, queue: dispatch_queue_t)
```

```objc
- (instancetype) initWithDevice:(MTRDevice *) device endpointID:(NSNumber *) endpointID queue:(dispatch_queue_t) queue;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrclusterotasoftwareupdaterequestor-5qeao/init(device:endpointid:queue:))*
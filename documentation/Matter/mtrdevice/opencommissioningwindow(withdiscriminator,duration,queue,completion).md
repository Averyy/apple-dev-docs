# openCommissioningWindow(withDiscriminator:duration:queue:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Opens a commissioning window on the device, using a random setup passcode.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+
- Mac Catalyst 17.0+
- macOS 14.0+
- tvOS 17.0+
- visionOS 1.0+
- watchOS 10.0+

## Declaration

```swift
func openCommissioningWindow(withDiscriminator discriminator: NSNumber, duration: NSNumber, queue: dispatch_queue_t, completion: @escaping @Sendable (MTRSetupPayload?, (any Error)?) -> Void)
```

```swift
func openCommissioningWindow(withDiscriminator discriminator: NSNumber, duration: NSNumber, queue: dispatch_queue_t) async throws -> MTRSetupPayload
```

```objc
- (void) openCommissioningWindowWithDiscriminator:(NSNumber *) discriminator duration:(NSNumber *) duration queue:(dispatch_queue_t) queue completion:(MTRDeviceOpenCommissioningWindowHandler) completion;
```

## Discussion

On success, the method calls `completion` on `queue` with the [`MTRSetupPayload`](../mtrsetuppayload.md) that you use to commission the device.

## Parameters

- `discriminator`: The discriminator to use for the commissionable advertisement.
- `duration`: The duration, in seconds, during which the commissioning window stays open.
- `queue`: The queue on which the method calls `completion`.
- `completion`: A handler that the method calls with the setup payload on success, or with an error.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevice/opencommissioningwindow(withdiscriminator:duration:queue:completion:))*
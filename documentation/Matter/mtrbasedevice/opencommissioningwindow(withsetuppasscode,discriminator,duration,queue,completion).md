# openCommissioningWindow(withSetupPasscode:discriminator:duration:queue:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Opens a commissioning window on the device using the specified setup passcode.

**Availability**:
- iOS 16.2+
- iPadOS 16.2+
- Mac Catalyst 16.2+
- macOS 13.1+
- tvOS 16.2+
- visionOS 1.0+
- watchOS 9.2+

## Declaration

```swift
func openCommissioningWindow(withSetupPasscode setupPasscode: NSNumber, discriminator: NSNumber, duration: NSNumber, queue: dispatch_queue_t, completion: @escaping @Sendable (MTRSetupPayload?, (any Error)?) -> Void)
```

```swift
func openCommissioningWindow(withSetupPasscode setupPasscode: NSNumber, discriminator: NSNumber, duration: NSNumber, queue: dispatch_queue_t) async throws -> MTRSetupPayload
```

```objc
- (void) openCommissioningWindowWithSetupPasscode:(NSNumber *) setupPasscode discriminator:(NSNumber *) discriminator duration:(NSNumber *) duration queue:(dispatch_queue_t) queue completion:(MTRDeviceOpenCommissioningWindowHandler) completion;
```

## Discussion

On success, the method calls `completion` on `queue` with the [`MTRSetupPayload`](../mtrsetuppayload.md) that you use to commission the device.

## Parameters

- `setupPasscode`: The setup passcode to use for the commissioning window. To generate a valid random passcode, use `generateRandomSetupPasscode` on [`MTRSetupPayload`](../mtrsetuppayload.md).
- `discriminator`: The discriminator to use for the commissionable advertisement.
- `duration`: The duration, in seconds, that the commissioning window stays open.
- `queue`: The queue on which the method calls `completion`.
- `completion`: A handler that the method calls with the setup payload on success, or with an error.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbasedevice/opencommissioningwindow(withsetuppasscode:discriminator:duration:queue:completion:))*
# MTRSetMessageReliabilityParameters(_:_:_:_:)

**Framework**: Matter  
**Kind**: func  
**Role**: Function

Sets the message reliability protocol parameters for all controllers.

**Availability**:
- iOS 17.6+
- iPadOS 17.6+
- Mac Catalyst 17.6+
- macOS 14.6+
- tvOS 17.6+
- visionOS 1.0+
- watchOS 10.6+

## Declaration

```swift
func MTRSetMessageReliabilityParameters(_ idleRetransmitMs: NSNumber?, _ activeRetransmitMs: NSNumber?, _ activeThresholdMs: NSNumber?, _ additionalRetransmitDelayMs: NSNumber?)
```

```c
extern void MTRSetMessageReliabilityParameters(NSNumber *idleRetransmitMs, NSNumber *activeRetransmitMs, NSNumber *activeThresholdMs, NSNumber *additionalRetransmitDelayMs);
```

## Discussion

The change applies to already-running controllers as well, and lets you control retransmit delays to account for high-latency networks.

Because the controller communicates message reliability protocol (MRP) parameters to peers during session setup, calling this function does not affect existing sessions; it affects only sessions that the controller establishes after the call.

Setting all arguments to `nil` resets the MRP parameters to their default values.

Setting some arguments to non-`nil` changes only those values and keeps the current values for any arguments that are `nil`, rather than resetting them to defaults.

Specify non-`nil` arguments as an integer number of milliseconds.

## Parameters

- `idleRetransmitMs`: The minimum interval between retransmits for a peer that sends messages to the controller, when the peer thinks the controller is “idle” and might have its radio turned on only intermittently.
- `activeRetransmitMs`: The minimum interval between retransmits for a peer that sends messages to the controller, when the peer thinks the controller is “active” and has its radio turned on consistently.
- `activeThresholdMs`: The amount of time a controller stays in “active” mode after network activity.
- `additionalRetransmitDelayMs`: The additional delay between retransmits for messages that the controller sends, on top of whatever delay the other side requests through its MRP parameters.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrsetmessagereliabilityparameters(_:_:_:_:))*
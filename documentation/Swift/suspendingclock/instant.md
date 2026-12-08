# SuspendingClock.Instant

**Framework**: Swift  
**Kind**: struct  
**Role**: Structure

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.0+
- macOS 13.0+
- tvOS 16.0+
- visionOS 1.0+
- watchOS 9.0+

## Declaration

```swift
struct Instant
```

## Topics

### Operators
- [static func + (SuspendingClock.Instant, Duration) -> SuspendingClock.Instant](./instant/plus%28_,_%29.md)
- [static func += (inout SuspendingClock.Instant, Duration)](./instant/pluseq%28_,_%29.md)
- [static func - (SuspendingClock.Instant, Duration) -> SuspendingClock.Instant](./instant/minus%28_,_%29-7hsct.md)
- [static func - (SuspendingClock.Instant, SuspendingClock.Instant) -> Duration](./instant/minus%28_,_%29-883fd.md)
- [static func -= (inout SuspendingClock.Instant, Duration)](./instant/minuseq%28_,_%29.md)
### Type Properties
- [static var now: SuspendingClock.Instant](./instant/now.md)
### Default Implementations
- [Comparable Implementations](./instant/comparable-implementations.md)
- [Decodable Implementations](./instant/decodable-implementations.md)
- [Encodable Implementations](./instant/encodable-implementations.md)
- [Equatable Implementations](./instant/equatable-implementations.md)
- [Hashable Implementations](./instant/hashable-implementations.md)
- [InstantProtocol Implementations](./instant/instantprotocol-implementations.md)

## Relationships

### Conforms To
- [Comparable](../comparable.md)
- [Copyable](../copyable.md)
- [Decodable](../decodable.md)
- [Encodable](../encodable.md)
- [Equatable](../equatable.md)
- [Escapable](../escapable.md)
- [Hashable](../hashable.md)
- [InstantProtocol](../instantprotocol.md)
- [Sendable](../sendable.md)
- [SendableMetatype](../sendablemetatype.md)

## See Also

### Accessing Points in Time
- [static var now: SuspendingClock.Instant](./now-swift.type.property.md)
  The current instant accounting for machine suspension.
- [var systemEpoch: SuspendingClock.Instant](./systemepoch.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/suspendingclock/instant)*
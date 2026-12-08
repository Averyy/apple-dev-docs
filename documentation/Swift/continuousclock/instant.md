# ContinuousClock.Instant

**Framework**: Swift  
**Kind**: struct  
**Role**: Structure

A continuous point in time used for `ContinuousClock`.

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
- [static func + (ContinuousClock.Instant, Duration) -> ContinuousClock.Instant](./instant/plus%28_,_%29.md)
- [static func += (inout ContinuousClock.Instant, Duration)](./instant/pluseq%28_,_%29.md)
- [static func - (ContinuousClock.Instant, ContinuousClock.Instant) -> Duration](./instant/minus%28_,_%29-4vp5e.md)
- [static func - (ContinuousClock.Instant, Duration) -> ContinuousClock.Instant](./instant/minus%28_,_%29-8g3es.md)
- [static func -= (inout ContinuousClock.Instant, Duration)](./instant/minuseq%28_,_%29.md)
### Type Properties
- [static var now: ContinuousClock.Instant](./instant/now.md)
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
- [static var now: ContinuousClock.Instant](./now-swift.type.property.md)
  The current continuous instant.
- [var systemEpoch: ContinuousClock.Instant](./systemepoch.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/continuousclock/instant)*
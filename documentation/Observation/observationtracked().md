# ObservationTracked()

**Framework**: Observation  
**Kind**: macro  
**Role**: Macro

Synthesizes a property for accessors.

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
@attached(accessor, names: named(init), named(get), named(set), named(_modify))
@attached(peer, names: prefixed(`_`)) macro ObservationTracked()
```

## Overview

The [Observation](./Observation.md) module uses this macro. Its use outside of the framework isn’t necessary.

## See Also

### Fine-tuning
- [macro ObservationIgnored()](./observationignored%28%29.md)
  Disables observation tracking of a property.


---

*[View on Apple Developer](https://developer.apple.com/documentation/observation/observationtracked())*
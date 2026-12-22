# Audio.Scattering

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

An object that holds a set of scattering data.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
struct Scattering
```

## Overview

The scattering coefficient is a value between zero and one that describes the proportion of incident sound energy that is diffused or redirected by a surface, rather than absorbed.

Create scattering data from an array of ten octave-band coefficients, a dictionary of frequency–coefficient pairs, or a dictionary literal:

```swift
// From an array of ten octave-band coefficients:
let data = Audio.Scattering([0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.07, 0.08, 0.09, 0.10])

// From a dictionary of frequency–coefficient pairs:
let data = Audio.Scattering([500: 0.3, 1000: 0.4, 4000: 0.5])

// From a dictionary literal:
let data: Audio.Scattering = [500: 0.3, 1000: 0.4, 4000: 0.5]
```

## Topics

### Creating a scattering value
- [static func uniform(Float) -> Audio.Scattering](./scattering/uniform%28_%29.md)
  Creates a scattering data set with the coefficient applied uniformly for every frequency.
- [init(_:)](./scattering/init%28_%29.md)
  Creates a scattering data set from a sequence of pairs of center frequency and scattering coefficient.
- [init(dictionaryLiteral: (Float, Float)...)](./scattering/init%28dictionaryliteral%29.md)
  Creates a scattering data set from a sequence of pairs of center frequency and scattering coefficient.
- [static let `default`: Audio.Scattering](./scattering/default.md)
  The default set of scattering data.
### Scaling scattering
- [func scaled(by: (Float) -> Float) -> Audio.Scattering](./scattering/scaled%28by%29.md)
  Scale the scattering data by a frequency-dependent scalar value between -1 and 1.
### Default Implementations
- [ExpressibleByDictionaryLiteral Implementations](./scattering/expressiblebydictionaryliteral-implementations.md)

## Relationships

### Conforms To
- [Copyable](../../Swift/copyable.md)
- [Equatable](../../Swift/equatable.md)
- [Escapable](../../Swift/escapable.md)
- [ExpressibleByDictionaryLiteral](../../Swift/expressiblebydictionaryliteral.md)
- [Hashable](../../Swift/hashable.md)
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)

## See Also

### Defining acoustic properties
- [struct Material](./material.md)
  A type that describes the acoustic characteristics of a surface.
- [struct Absorption](./absorption.md)
  An object that holds a set of absorption data.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/audio/scattering)*
# forEach(_:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Iterate over pairs of elements.

**Availability**:
- iOS 15.0+
- iPadOS 15.0+
- Mac Catalyst 15.0+
- macOS 12.0+
- tvOS 26.0+
- visionOS

## Declaration

```swift
func forEach(_ body: (Element, Element) throws -> Void) rethrows
```

**Other overloads**:

```swift
func forEach(_ body: (Element, Element, Element) throws -> Void) rethrows
```

```swift
func forEach(_ body: (Element, Element, Element, Element) throws -> Void) rethrows
```

## See Also

### Iterating the elements of a buffer
- [func forEach((Element, Element, Element) throws -> Void) rethrows](./foreach%28_%29-7o3tb.md)
  Iterate over three elements per step.
- [func forEach((Element, Element, Element, Element) throws -> Void) rethrows](./foreach%28_%29-xhri.md)
  Iterate over four elements per step.
- [func usingRate(MeshBuffers.Rate) -> MeshBuffer<Element>](./usingrate%28_%29.md)
  New object with updated rate.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/meshbuffer/foreach(_:)-53vhs)*
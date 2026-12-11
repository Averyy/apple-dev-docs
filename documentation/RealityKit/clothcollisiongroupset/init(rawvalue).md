# init(rawValue:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a collision group set from a raw bitmask value.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
init(rawValue: UInt32)
```

## Parameters

- `rawValue`: A 32-bit bitmask where each set bit represents a group between 1 and 32.

## See Also

### Creating a group set
- [init(groups: [Int])](./init%28groups%29.md)
  Creates a collision group set from an array of numbered groups.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothcollisiongroupset/init(rawvalue:))*
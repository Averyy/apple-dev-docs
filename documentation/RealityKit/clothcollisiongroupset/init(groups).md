# init(groups:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a collision group set from an array of numbered groups.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
init(groups: [Int])
```

## Parameters

- `groups`: The groups contained in the set. A maximum of 32 groups can be used, identified by values between 1 and 32.

## See Also

### Creating a group set
- [init(rawValue: UInt32)](./init%28rawvalue%29.md)
  Creates a collision group set from a raw bitmask value.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothcollisiongroupset/init(groups:))*
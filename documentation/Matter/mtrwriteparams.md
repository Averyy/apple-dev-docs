# MTRWriteParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

An object that controls the behavior of cluster writes.

**Availability**:
- iOS 16.1+
- iPadOS 16.1+
- Mac Catalyst 16.1+
- macOS 13.0+
- tvOS 16.1+
- visionOS 1.0+
- watchOS 9.1+

## Declaration

```swift
class MTRWriteParams
```

```objc
@interface MTRWriteParams : NSObject
```

## Overview

This object controls the behavior of cluster writes. If you do not provide one (that is, you pass `nil` for the `MTRWriteParams` argument), the framework treats it as a default-initialized object.

## Topics

### Instance Properties
- [var dataVersion: NSNumber?](./mtrwriteparams/dataversion.md)
  Sets the data version for the Write Request for the interaction.
- [var timedWriteTimeout: NSNumber?](./mtrwriteparams/timedwritetimeout.md)
  Controls whether the write is a timed write.
### Initializers
- [init?(coder: NSCoder)](./mtrwriteparams/init%28coder%29.md)

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSCoding](../Foundation/nscoding.md)
- [NSCopying](../Foundation/nscopying.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)
- [NSSecureCoding](../Foundation/nssecurecoding.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrwriteparams)*
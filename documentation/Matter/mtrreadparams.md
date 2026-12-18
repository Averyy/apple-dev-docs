# MTRReadParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

An object that controls the behavior of attribute and event reads and subscriptions.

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
class MTRReadParams
```

```objc
@interface MTRReadParams : NSObject
```

## Overview

This object controls the behavior of attribute and event reads and subscriptions. If you do not provide one (that is, you pass `nil` for the `MTRReadParams` argument), the framework treats it as a default-initialized object.

## Topics

### Instance Properties
- [var fabricFiltered: NSNumber?](./mtrreadparams/fabricfiltered.md)
- [var minEventNumber: NSNumber?](./mtrreadparams/mineventnumber.md)
  Sets a filter for which events will be reported in the read/subscribe interaction.
- [var shouldAssumeUnknownAttributesReportable: Bool](./mtrreadparams/shouldassumeunknownattributesreportable.md)
  A Boolean value that determines whether the framework assumes that attributes with no known schema are reportable through subscriptions.
- [var shouldFilterByFabric: Bool](./mtrreadparams/shouldfilterbyfabric.md)
  Whether the read/subscribe is fabric-filtered. The default is YES.
### Initializers
- [init?(coder: NSCoder)](./mtrreadparams/init%28coder%29.md)

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Inherited By
- [MTRSubscribeParams](./mtrsubscribeparams.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrreadparams)*
# MTRSubscribeParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

An object that controls the behavior of attribute and event subscriptions.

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
class MTRSubscribeParams
```

```objc
@interface MTRSubscribeParams : MTRReadParams
```

## Overview

This object controls the behavior of attribute and event subscriptions. If you do not provide one (that is, you pass `nil` for the `MTRSubscribeParams` argument), the framework treats it as a default-initialized object.

## Topics

### Initializers
- [init(minInterval: NSNumber, maxInterval: NSNumber)](./mtrsubscribeparams/init%28mininterval,maxinterval%29.md)
  Initialize an MTRSubscribeParams.  Must provide a minInterval and maxInterval; there are no default values for those.
- [- init](./mtrsubscribeparams/init.md)
  Creates subscribe parameters with placeholder intervals for backward compatibility.
### Instance Properties
- [var autoResubscribe: NSNumber?](./mtrsubscribeparams/autoresubscribe.md)
- [var keepPreviousSubscriptions: NSNumber?](./mtrsubscribeparams/keepprevioussubscriptions.md)
- [var maxInterval: NSNumber](./mtrsubscribeparams/maxinterval.md)
  The suggested maximum time, in seconds, during which the server can send no reports at all for this subscription.
- [var minInterval: NSNumber](./mtrsubscribeparams/mininterval.md)
  The minimum time, in seconds, between consecutive reports that a server sends for this subscription.
- [var shouldReplaceExistingSubscriptions: Bool](./mtrsubscribeparams/shouldreplaceexistingsubscriptions.md)
  Whether the subscribe should replace already-existing subscriptions.  The default value is YES.
- [var shouldReportEventsUrgently: Bool](./mtrsubscribeparams/shouldreporteventsurgently.md)
  Controls whether events will be reported urgently. The default value is YES.
- [var shouldResubscribeAutomatically: Bool](./mtrsubscribeparams/shouldresubscribeautomatically.md)
  Whether the subscription should automatically try to re-establish if it drops.  The default value is YES.
### Type Methods
- [class func new() -> Self](./mtrsubscribeparams/new%28%29.md)

## Relationships

### Inherits From
- [MTRReadParams](./mtrreadparams.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrsubscribeparams)*
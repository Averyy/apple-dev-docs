# MTREventReport

**Framework**: Matter  
**Kind**: class  
**Role**: Class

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
class MTREventReport
```

```objc
@interface MTREventReport : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtreventreport/init%28responsevalue%29.md)
### Instance Properties
- [var error: (any Error)?](./mtreventreport/error.md)
  If this specific path resulted in an error, the error (in the MTRInteractionErrorDomain or MTRErrorDomain) that corresponds to this path.
- [var eventNumber: NSNumber](./mtreventreport/eventnumber.md)
  eventNumber will only have a useful value if “error” is nil.
- [var eventTimeType: MTREventTimeType](./mtreventreport/eventtimetype.md)
- [var path: MTREventPath](./mtreventreport/path.md)
- [var priority: NSNumber](./mtreventreport/priority.md)
  priority will only have a useful value if “error” is nil.
- [var systemUpTime: TimeInterval](./mtreventreport/systemuptime.md)
- [var timestamp: NSNumber](./mtreventreport/timestamp.md)
- [var timestampDate: Date?](./mtreventreport/timestampdate.md)
- [var value: Any?](./mtreventreport/value.md)

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtreventreport)*
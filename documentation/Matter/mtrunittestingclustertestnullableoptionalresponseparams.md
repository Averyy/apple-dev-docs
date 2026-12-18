# MTRUnitTestingClusterTestNullableOptionalResponseParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the Test Nullable Optional Request command in the Unit Testing cluster returns, describing the argument it received.

**Availability**:
- iOS 16.4+
- iPadOS 16.4+
- Mac Catalyst 16.4+
- macOS 13.3+
- tvOS 16.4+
- visionOS 1.0+
- watchOS 9.4+

## Declaration

```swift
class MTRUnitTestingClusterTestNullableOptionalResponseParams
```

```objc
@interface MTRUnitTestingClusterTestNullableOptionalResponseParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrunittestingclustertestnullableoptionalresponseparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var originalValue: NSNumber?](./mtrunittestingclustertestnullableoptionalresponseparams/originalvalue.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrunittestingclustertestnullableoptionalresponseparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var value: NSNumber?](./mtrunittestingclustertestnullableoptionalresponseparams/value.md)
- [var wasNull: NSNumber?](./mtrunittestingclustertestnullableoptionalresponseparams/wasnull.md)
- [var wasPresent: NSNumber](./mtrunittestingclustertestnullableoptionalresponseparams/waspresent.md)

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Inherited By
- [MTRTestClusterClusterTestNullableOptionalResponseParams](./mtrtestclusterclustertestnullableoptionalresponseparams.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSCopying](../Foundation/nscopying.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrunittestingclustertestnullableoptionalresponseparams)*
# MTRGeneralDiagnosticsClusterTimeSnapshotResponseParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the Time Snapshot command in the General Diagnostics cluster returns, which carries the system time and the POSIX time.

**Availability**:
- iOS 18.4+
- iPadOS 18.4+
- Mac Catalyst 18.4+
- macOS 15.4+
- tvOS 18.4+
- visionOS 2.4+
- watchOS 11.4+

## Declaration

```swift
class MTRGeneralDiagnosticsClusterTimeSnapshotResponseParams
```

```objc
@interface MTRGeneralDiagnosticsClusterTimeSnapshotResponseParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrgeneraldiagnosticsclustertimesnapshotresponseparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var posixTimeMs: NSNumber?](./mtrgeneraldiagnosticsclustertimesnapshotresponseparams/posixtimems.md)
- [var systemTimeMs: NSNumber](./mtrgeneraldiagnosticsclustertimesnapshotresponseparams/systemtimems.md)

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSCopying](../Foundation/nscopying.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrgeneraldiagnosticsclustertimesnapshotresponseparams)*
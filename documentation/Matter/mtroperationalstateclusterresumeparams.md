# MTROperationalStateClusterResumeParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Resume command in the Operational State cluster, which resumes the paused operation of a device.

**Availability**:
- iOS 17.4+
- iPadOS 17.4+
- Mac Catalyst 17.4+
- macOS 14.4+
- tvOS 17.4+
- visionOS 1.1+
- watchOS 10.4+

## Declaration

```swift
class MTROperationalStateClusterResumeParams
```

```objc
@interface MTROperationalStateClusterResumeParams : NSObject
```

## Overview

Pass an instance of this type to the [`resume(with:completion:)`](./mtrbaseclusteroperationalstate/resume%28with,completion%29.md) method.

## Topics

### Instance Properties
- [var serverSideProcessingTimeout: NSNumber?](./mtroperationalstateclusterresumeparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtroperationalstateclusterresumeparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtroperationalstateclusterresumeparams)*
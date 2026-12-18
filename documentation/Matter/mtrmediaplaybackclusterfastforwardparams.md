# MTRMediaPlaybackClusterFastForwardParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Fast Forward command in the Media Playback cluster, which advances through media.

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
class MTRMediaPlaybackClusterFastForwardParams
```

```objc
@interface MTRMediaPlaybackClusterFastForwardParams : NSObject
```

## Overview

Pass an instance of this type to the [`fastForward(with:completion:)`](./mtrbaseclustermediaplayback/fastforward%28with,completion%29.md) method.

## Topics

### Instance Properties
- [var serverSideProcessingTimeout: NSNumber?](./mtrmediaplaybackclusterfastforwardparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrmediaplaybackclusterfastforwardparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var audioAdvanceUnmuted: NSNumber?](./mtrmediaplaybackclusterfastforwardparams/audioadvanceunmuted.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrmediaplaybackclusterfastforwardparams)*
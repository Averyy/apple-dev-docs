# MTRMediaPlaybackClusterActivateTextTrackParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Activate Text Track command in the Media Playback cluster, which sets the active text track of the streaming media.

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
class MTRMediaPlaybackClusterActivateTextTrackParams
```

```objc
@interface MTRMediaPlaybackClusterActivateTextTrackParams : NSObject
```

## Overview

Pass an instance of this type to the [`activateTextTrack(with:completion:)`](./mtrbaseclustermediaplayback/activatetexttrack%28with,completion%29.md) method.

## Topics

### Instance Properties
- [var serverSideProcessingTimeout: NSNumber?](./mtrmediaplaybackclusteractivatetexttrackparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrmediaplaybackclusteractivatetexttrackparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var trackID: String](./mtrmediaplaybackclusteractivatetexttrackparams/trackid.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrmediaplaybackclusteractivatetexttrackparams)*
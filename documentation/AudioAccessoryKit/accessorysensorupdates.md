# AccessorySensorUpdates

**Framework**: AudioAccessoryKit  
**Kind**: struct  
**Role**: Structure

An asynchronous sequence of raw head-tracking sensor frames from a connected audio accessory.

**Availability**:
- iOS 27.0+

## Declaration

```swift
struct AccessorySensorUpdates
```

## Overview

This structure conforms to `AsyncSequence`. Iterate it within your audio-rendering extension to receive head-tracking sensor data for your accessory. To set up the audio-rendering extension, see [Rendering Spatial Audio from Bluetooth headphones](../AudioToolbox/rendering-spatial-audio-from-bluetooth-headphones.md).

Your app implements a data-provider extension ([`AccessoryDataProvider`](../AccessoryTransportExtension/accessorydataprovider.md)) that forwards head-tracking sensor data through [`AudioAccessoryHeadTracking`](./audioaccessoryheadtracking.md).

Create this sequence by passing the renderer’s `deviceUID` value to [`init(for:)`](./accessorysensorupdates/init%28for%29.md).

This sequence yields an element for each frame, which is the unaltered payload your data-provider extension sends; for more information, see [`sendDataToAudioExtension(_:)`](./audioaccessoryheadtracking/session/senddatatoaudioextension%28_%29.md). Decode each frame using the byte format your data-provider extension defines.

## Topics

### Creating a sequence
- [init(for: String)](./accessorysensorupdates/init%28for%29.md)
  Initializes a sensor update sequence for the specified accessory.
### Checking availability
- [static var isSupported: Bool](./accessorysensorupdates/issupported.md)
  A Boolean value that indicates whether the system supports head-tracking sensor data updates.
### Handling stream errors
- [AccessorySensorUpdates.StreamError](./accessorysensorupdates/streamerror.md)
  An error that a sensor update sequence throws when it can’t continue delivering data.

## Relationships

### Conforms To
- [AsyncSequence](../Swift/asyncsequence.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Spatial Audio
- [class AudioAccessoryHeadTracking](./audioaccessoryheadtracking.md)
  A class that forwards head-tracking sensor data from your audio accessory to the system’s Spatial Audio renderer.


---

*[View on Apple Developer](https://developer.apple.com/documentation/audioaccessorykit/accessorysensorupdates)*
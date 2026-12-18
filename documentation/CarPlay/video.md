# Video

**Framework**: CarPlay

Build an app that plays video content exclusively.

## Overview

A video app plays video content through the CarPlay interface. Create this type of app if your app manages video content exclusively and doesn’t offer audio-only content. In your app’s interface, organize content using lists and other standard elements. Initiate the playing of video content using a video framework like [AVKit](../AVKit/AVKit.md) or [AVFoundation](../AVFoundation/AVFoundation.md).

This type of app supports the following CarPlay templates:

- [`CPNowPlayingTemplate`](./cpnowplayingtemplate.md)
- [`CPSearchTemplate`](./cpsearchtemplate.md)
- [`CPTabBarTemplate`](./cptabbartemplate.md)
- [`CPListTemplate`](./cplisttemplate.md)
- [`CPGridTemplate`](./cpgridtemplate.md)
- [`CPVoiceControlTemplate`](./cpvoicecontroltemplate.md)
- [`CPActionSheetTemplate`](./cpactionsheettemplate.md)
- [`CPAlertTemplate`](./cpalerttemplate.md)

> **Note**: CarPlay video apps also run on Apple HomeView without any modifications.

## Topics

### Essentials
- [CarPlay Video App](../BundleResources/entitlements/com.apple.developer.carplay-video.md)
  A Boolean value that indicates whether the CarPlay app plays video content.
- [Integrating your video app with CarPlay](./integrating-your-video-app-with-carplay.md)
  Sync streaming video playback between CarPlay and your app.

## See Also

### CarPlay app types
- [Audio](./audio.md)
  Build an app that plays audio or video content.
- [Communication](./communication-apps.md)
  Build an app that offers SiriKit messaging or VoIP calling services.
- [Driving task](./driving-task.md)
  Build an app that helps people perform driving-related tasks.
- [EV charging](./ev-charging.md)
  Build an app that provides helpful information about nearby charging facilities.
- [Fueling](./fueling.md)
  Build an app that provides helpful information about nearby fueling stations.
- [Navigation](./navigation-apps.md)
  Build an app that provides turn-by-turn directions to someone while driving.
- [Parking](./parking.md)
  Build an app that provides helpful information about nearby parking facilities.
- [Public safety](./public-safety.md)
  Build an app that offers public safety information to someone who’s driving.
- [Quick food ordering](./quick-food-ordering.md)
  Build an app that helps someone order food for pickup.
- [Voice-based conversation](./voice-based-conversation.md)
  Build an app that responds to questions or requests and performs actions.


---

*[View on Apple Developer](https://developer.apple.com/documentation/carplay/video)*
# Integrating your video app with CarPlay

**Framework**: CarPlay  
**Role**: Sample Code  
**Download**: [IntegratingYourVideoAppWithCarPlay.zip](https://docs-assets.developer.apple.com/published/26db8f6a8257/IntegratingYourVideoAppWithCarPlay.zip)

Sync streaming video playback between CarPlay and your app.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- Xcode 27.3+

## Overview

Video apps play video through CarPlay on the screens of supported vehicles and on Apple HomeView. A *host* is the CarPlay environment that presents your app’s content, such as a vehicle’s screen or Apple HomeView. In a vehicle, video plays only while the vehicle is parked. When the vehicle starts moving, CarPlay continues playback as audio. This sample code project demonstrates how to build a video app for CarPlay. It shows a catalog of streaming videos that people can browse, play, and mark as favorites. Each video’s playback state and progress show people which videos they’ve watched and which one is playing. People can also ask Siri to play a video. The sample checks whether the host supports video, and it plays audio only when the host doesn’t.

The sample’s scene delegate, `CarPlaySceneDelegate`, conforms to [`CPTemplateApplicationSceneDelegate`](./cptemplateapplicationscenedelegate.md) and sets up the CarPlay interface. For more information about adding a CarPlay scene, see [Building your app’s initial CarPlay interface](./building-your-apps-initial-carplay-interface.md).

## Configure the sample code project

This sample code project requires the [`CarPlay Video App`](../BundleResources/entitlements/com.apple.developer.carplay-video.md) entitlement. To configure the sample code project, complete the following steps:

1. Request the CarPlay video entitlement and configure the Xcode project, as described in [Preparing your iOS app for CarPlay development](./preparing-your-ios-app-for-carplay-development.md).
2. In the Signing & Capabilities tab of the project editor in Xcode, select your development team. If you need to, change the bundle identifier to one that your team can register.
3. In the Signing & Capabilities tab of the project editor in Xcode, add the Background Modes capability.
4. Enable the “Audio, AirPlay, and Picture in Picture” mode. The sample needs this mode to keep playing audio after CarPlay stops showing the video. Xcode adds the Required background modes key, [`UIBackgroundModes`](../BundleResources/information-property-list/uibackgroundmodes.md), to your target’s Info pane. For more information, see [Configuring background execution modes](../Xcode/configuring-background-execution-modes.md).

> **Note**: In a vehicle, the app appears on the Home Screen only when the vehicle supports video. If the icon doesn’t appear when you run the sample in a vehicle, check that the vehicle supports video.

After you configure the project, build and run the sample app on an iPhone running iOS 27.3 or later and connect it to CarPlay, or use the CarPlay Simulator. To test the sample in the CarPlay Simulator, use the window controls to choose the Standard Video Playback configuration. Tap CarPlayVideoSample on the Home Screen, then tap a video in the CarPlay Videos tab to start it. The Now Playing screen shows the video’s title and progress while the video plays. For more information about the CarPlay Simulator, see [Testing your app in CarPlay Simulator](./testing-your-app-in-carplay-simulator.md).

You can also test the sample on Apple HomeView. Install it on an iPhone running iOS 27.3 or later that you’ve paired with Apple HomeView.

## Handle communication with CarPlay

When someone launches the sample app in CarPlay, CarPlay instantiates the app’s initial scene and its delegate, `CarPlaySceneDelegate`. A template is a screen that CarPlay draws from the app’s data. For the templates your app can use, see [Explore the templates available to your app](./building-your-apps-initial-carplay-interface.md#Explore-the-templates-available-to-your-app). CarPlay also creates a [`CPInterfaceController`](./cpinterfacecontroller.md) — the object that manages the templates on the CarPlay screen — and passes it to the delegate’s [`templateApplicationScene(_:didConnect:)`](./cptemplateapplicationscenedelegate/templateapplicationscene%28_,didconnect%29.md) method. The interface controller requires the delegate to provide a root template: the template that the app installs as the root of the interface, which is the first template on CarPlay’s navigation stack.

The sample app uses a tab bar as its root template to let people switch quickly between the Videos, Favorites, and Settings tabs. It builds a [`CPTabBarTemplate`](./cptabbartemplate.md) from a videos list, a favorites list, and a settings list, and sets it as the root template in that method. The `connectSession(interfaceController:)` method configures the session, as described in [Check whether the host supports video](./integrating-your-video-app-with-carplay.md#Check-whether-the-host-supports-video), and installs the Now Playing buttons:

```swift
func templateApplicationScene(
    _ templateApplicationScene: CPTemplateApplicationScene,
    didConnect interfaceController: CPInterfaceController) {
    self.interfaceController = interfaceController
    connectSession(interfaceController: interfaceController)

    Task {
        let tabBarTemplate = CPTabBarTemplate(templates: [
                makeVideosTemplate(),
                makeFavoritesTemplate(),
                makeSettingsTemplate(interfaceController: interfaceController)
            ])
            
        do {
            try await interfaceController.setRootTemplate(tabBarTemplate, animated: true)
            videosTab.startPrefetchingDurations()
        } catch {
            ...
        }
    }
}
```

When CarPlay disconnects, the system calls [`templateApplicationScene(_:didDisconnectInterfaceController:)`](./cptemplateapplicationscenedelegate/templateapplicationscene%28_,diddisconnectinterfacecontroller%29.md) on `CarPlaySceneDelegate`. The sample stops playback through `VideoManager`, its class that plays videos, then clears its reference to the interface controller:

```swift
func templateApplicationScene(
    _ templateApplicationScene: CPTemplateApplicationScene,
    didDisconnectInterfaceController interfaceController: CPInterfaceController) {
    ...
    VideoManager.shared.stop()
    self.interfaceController = nil
    sessionConfiguration = nil
    ...
}
```

## Check whether the host supports video

Video playback in CarPlay requires a host that supports video. The [`supportsVideoPlayback`](./cpsessionconfiguration/supportsvideoplayback.md) property of [`CPSessionConfiguration`](./cpsessionconfiguration.md) reports whether the host supports video. When CarPlay connects, the sample app creates its session configuration and sets the preferred presentation from the host’s video support, which decides whether CarPlay shows video or plays only audio:

```swift
func configureSession() {
    let configuration = CPSessionConfiguration(delegate: self)
    sessionConfiguration = configuration

    let supportsVideoPlayback = configuration.supportsVideoPlayback

    VideoManager.shared.assetPlaybackStore.updatePreferredPresentation(PlaybackPresentation(supportsVideoPlayback: supportsVideoPlayback))
}
```

The value of `supportsVideoPlayback` doesn’t change while the app runs, so the sample reads it once, when CarPlay connects. The Vehicle Video row in Settings keeps that value for the session.

The sample app maps `supportsVideoPlayback` to its own `PlaybackPresentation` type, which has a video case and an audio case: `.video` when it’s `true`, and `.audio` otherwise. When the app builds a video’s playback configuration, it converts that value to a [`CPPlaybackConfiguration.Presentation`](./cpplaybackconfiguration/presentation.md) with the extension below. CarPlay uses that presentation to show the video or play only its audio:

```swift
extension CPPlaybackConfiguration.Presentation {
    /// Creates the CarPlay presentation for the given app-level presentation.
    init(_ presentation: PlaybackPresentation) {
        self = presentation == .video ? .video : .audio
    }
}
```

The sample app passes the presentation to CarPlay in each video’s playback configuration. See [Listen for video playback changes](./integrating-your-video-app-with-carplay.md#Listen-for-video-playback-changes).

## Listen for video playback changes

People can start, pause, or replay a video from several places: the CarPlay list, the details screen (opened from the info button on Now Playing, as described in [Show details for a video](./integrating-your-video-app-with-carplay.md#Show-details-for-a-video)), the Now Playing screen, Apple HomeView, or the iPhone Videos tab. The sample provides a custom `VideoManager` class to manage playback for both the iPhone interface and the CarPlay scene. Whenever someone starts, pauses, or replays a video, `VideoManager` updates the video’s state, and the video’s rows update to match.

Each row in the CarPlay Videos tab conforms to [`CPPlayableItem`](./cpplayableitem.md), which lets it show playback information. The sample sets a [`CPPlaybackConfiguration`](./cpplaybackconfiguration.md) on each row, so CarPlay can show the video’s playback state. The configuration holds the play, pause, or replay action, the elapsed time, and the duration. The sample keeps each video’s state in the store, an instance of its custom `AssetPlaybackStore` class. The store’s `preferredPresentation` property holds the presentation that every configuration uses.

`VideoManager` records each video’s elapsed time while the video plays, so the progress on each row stays current. The sample updates the rows whenever the store’s state or its preferred presentation changes. The custom `VideosTab` type watches both in its `startObservingPlayback()` method, which runs when the tab builds the Videos template. The sample’s `Task.observingChanges(of:onChange:)` helper runs `onChange` once with the current values, then again each time they change:

```swift
private func startObservingPlayback() {
    playbackObservationTask?.cancel()
    let store = store
    playbackObservationTask = Task.observingChanges(
        of: { (store.allStates, store.preferredPresentation) },
        onChange: { [weak self] _ in self?.refreshElementRows() }
    )
}
```

When the store doesn’t track a video yet, the sample uses a default `AssetPlaybackState`, which holds one video’s action, elapsed time, and duration. The sample’s `CPPlaybackConfiguration(state:preferredPresentation:)` initializer then maps the video’s state to the fields that CarPlay reads: the action, elapsed time, and duration. It also takes the store’s `preferredPresentation` and converts it to a CarPlay presentation:

```swift
extension CPPlaybackConfiguration {
    @MainActor
    convenience init(state: AssetPlaybackState, preferredPresentation: PlaybackPresentation) {
        self.init(preferredPresentation: Presentation(preferredPresentation),
                  playbackAction: state.action.carPlayAction,
                  elapsedTime: state.elapsedTime,
                  duration: state.duration)
    }
}
```

## Choose a list style in Settings

To change how the CarPlay Videos tab shows the catalog, someone opens the Settings tab in CarPlay and chooses Appearance. The sample app shows four styles: card, thumbnail card, condensed list, and list. The card and thumbnail card styles both use [`CPListImageRowItemCardElement`](./cplistimagerowitemcardelement.md), the condensed style uses [`CPListImageRowItemCondensedElement`](./cplistimagerowitemcondensedelement.md), and the plain list uses [`CPListItem`](./cplistitem.md), which shows one item per row.

The sample’s `items(for:)` method builds the CarPlay items for the videos, as `VideoAsset` values, in the style that the Settings tab selects:

```swift
func items(for videos: [VideoAsset]) -> [CPListTemplateItem] {
    switch settings.appearance {
    case .card: cardItems(for: videos)
    case .condensed: condensedItems(for: videos)
    case .list: listItems(for: videos)
    case .thumbnailCard: thumbnailCardItems(for: videos)
    }
}
```

Each element can also show a badge on its poster image. The badge is WATCHED when the video’s last action is a replay, NEW when the sample’s catalog flags the video as new and it hasn’t played yet, and 4K when the catalog flags it as 4K. The first match wins, in that order.

## Show details for a video

The details screen also has a [`CPPlaybackConfiguration`](./cpplaybackconfiguration.md) for the video. When someone taps the info button on Now Playing, the sample app pushes a list template with a [`CPListTemplateDetailsHeader`](./cplisttemplatedetailsheader.md). The header shows the poster as a [`CPThumbnailImage`](./cpthumbnailimage.md), along with the video’s title and subtitle. Its body text shows the video’s length and resume point. It has two [`CPButton`](./cpbutton.md) actions: one that plays, pauses, or replays the video, and one that adds or removes it from favorites. The header sits above a More Videos list of the other videos. The header’s playback configuration lets CarPlay show the video’s progress. When the header’s buttons don’t change, the sample’s `refreshHeader(in:)` method updates only that configuration:

```swift
private func refreshHeader(in template: CPListTemplate) {
    let state = currentButtonState()
    if state != buttonState {
        buttonState = state
        template.listHeader = makeHeader(for: state)
    } else {
        template.listHeader?.playbackConfiguration = makePlaybackConfiguration()
    }
}
```

The sample publishes its playback commands with the [Now Playing](../NowPlaying/NowPlaying.md) framework. For more information, see [Publishing media sessions](../NowPlaying/publishing-media-sessions.md).

In the Settings tab, someone can turn on Open Details on Tap, which the sample saves in its `SettingsStore`. When the setting is on, tapping a video in the CarPlay Videos tab opens its details instead of starting playback. Opening the details of a different video first unloads the loaded video, so it stops and doesn’t stay on the host’s video surface. The sample keeps the unloaded video’s resume point. Opening the details of the loaded video leaves playback alone:

```swift
func choose(_ asset: VideoAsset) {
    let opensDetails = SettingsStore.shared.opensDetailsOnTap
    if opensDetails {
        stopForOtherVideo(asset)
        presentDetails(for: asset, followsPlayback: false)
    } else {
        select(asset)
    }
}
```

The details screen that opens this way doesn’t follow playback, so it stays on the video the person chose.

## Respond to Siri requests

People can ask Siri to play a video on iPhone, on Apple HomeView, or on the CarPlay screen of a vehicle that supports video. The sample app handles these requests with the App Intents framework. A video that Siri starts appears in CarPlay, because it uses the same `VideoManager` playback state as a video that someone starts with a tap. For more information, see [Getting started with the App Intents framework](../AppIntents/getting-started-with-the-app-intents-framework.md), [Apple Intelligence and Siri AI](../AppIntents/apple-intelligence-and-siri-ai.md), and [Video](../AppIntents/app-schema-domain-video.md).

The sample’s `PlayContentIntent`, the app intent that handles Siri’s request to play a video, finds the matching `VideoAsset`. If that video is already current, the intent resumes it. Otherwise, the intent begins playback of that video through `VideoManager`:

```swift
@MainActor
func perform() async throws -> some IntentResult {
    ...
    let manager = VideoManager.shared
    if manager.currentAsset?.id == asset.id {
        manager.resume()
    } else {
        manager.beginPlayback(of: asset)
    }
    ...
}
```

The sample also tells the system about the videos people start or resume, and the text they search for in the iPhone Videos tab. The sample donates these actions in the background, so Siri can predict and disambiguate requests.

## See Also

### Essentials
- [CarPlay Video App](../BundleResources/entitlements/com.apple.developer.carplay-video.md)
  A Boolean value that indicates whether the CarPlay app plays video content.


---

*[View on Apple Developer](https://developer.apple.com/documentation/carplay/integrating-your-video-app-with-carplay)*
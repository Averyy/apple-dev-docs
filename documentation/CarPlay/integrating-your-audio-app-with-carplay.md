# Integrating your audio app with CarPlay

**Framework**: CarPlay  
**Role**: Sample Code  
**Download**: [IntegratingYourAudioAppWithCarPlay.zip](https://docs-assets.developer.apple.com/published/3ecf8412ff14/IntegratingYourAudioAppWithCarPlay.zip)

Control playback of audio files from a vehicle’s built-in screen.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- Xcode 27.0+

## Overview

This sample code project demonstrates how to play audio files in a vehicle using CarPlay. The sample app shows a list of bundled sounds on the vehicle’s display. The sample app randomly chooses one sound and pins it to the top of the list with a play/pause button. The header shows whether that sound is playing or paused. Each sound in the list shows its playback state and how far along it is, so people can see at a glance what’s playing. People can also show or hide the mini player from the Settings tab. People can also ask Siri to play a sound, and the list shows which sound is playing.

The sample app’s application scene manifest includes a CarPlay scene. The scene’s delegate is the sample’s custom `CarPlaySceneDelegate` type, which conforms to [`CPTemplateApplicationSceneDelegate`](./cptemplateapplicationscenedelegate.md) and sets up the app’s CarPlay interface. For more information about adding a CarPlay scene, see [Building your app’s initial CarPlay interface](./building-your-apps-initial-carplay-interface.md).

## Configure the sample code project

This sample code project requires the [`CarPlay Audio App`](../BundleResources/entitlements/com.apple.developer.carplay-audio.md) entitlement. To configure the sample code project, complete the following steps:

1. Complete the steps in [Preparing your iOS app for CarPlay development](./preparing-your-ios-app-for-carplay-development.md) to request the [`CarPlay Audio App`](../BundleResources/entitlements/com.apple.developer.carplay-audio.md) entitlement and configure the Xcode project.
2. In the Signing & Capabilities tab of the project editor in Xcode, add the Background Modes capability, then enable the “Audio, AirPlay, and Picture in Picture” mode. Xcode adds the [`UIBackgroundModes`](../BundleResources/information-property-list/uibackgroundmodes.md) (“Required background modes”) key to your target’s Info pane. For more information, see [Configuring background execution modes](../Xcode/configuring-background-execution-modes.md).

After you configure the project, build and run the sample on an iPhone running iOS 27 or later and connect it to CarPlay, or use the CarPlay Simulator. For more information about the CarPlay Simulator, see [Testing your app in CarPlay Simulator](./testing-your-app-in-carplay-simulator.md).

You can also test the sample in Apple HomeView. Install it on an iPhone running iOS 27.2 or later that you’ve paired with Apple HomeView.

## Handle communication with CarPlay

When someone launches the sample app in CarPlay, CarPlay instantiates the sample app’s initial scene and its delegate, `CarPlaySceneDelegate`. CarPlay also creates a [`CPInterfaceController`](./cpinterfacecontroller.md) — the object that manages the templates on the CarPlay screen — and passes it to the delegate’s [`templateApplicationScene(_:didConnect:)`](./cptemplateapplicationscenedelegate/templateapplicationscene%28_,didconnect%29.md) method. The interface controller requires a root template before it can display any content.

The sample app uses a tab bar as its root template to let people switch quickly between the Sounds and Settings tabs. It builds a [`CPTabBarTemplate`](./cptabbartemplate.md) from a sounds list and a settings list, and sets it as the root template in that method:

```swift
func templateApplicationScene(_ templateApplicationScene: CPTemplateApplicationScene, 
                              didConnect interfaceController: CPInterfaceController) {            
    self.interfaceController = interfaceController                        
    CarPlayEventLogger.shared.log("CarPlay connected")
          
    Task {
        let tabBarTemplate = self.makeTabBarTemplate(interfaceController: interfaceController)
              
        do {
             try await interfaceController.setRootTemplate(tabBarTemplate.template, animated: true)
             CarPlayEventLogger.shared.log("Root tab bar template presented")
             self.startObservingSoundPlayback(items: tabBarTemplate.items, featured: tabBarTemplate.featured)
        } catch {
            CarPlayEventLogger.shared.log("Failed to present root template: \(error.localizedDescription)")
        }
    }                       
}                   
```

> **Note**: The sample app records CarPlay and playback events using `CarPlayEventLogger`, and the events appear in the CarPlay Log tab of the sample app’s iOS interface. The log exists only in memory for the current session.

When CarPlay disconnects, the sample app no longer has an interface controller to manage templates on the CarPlay screen. `CarPlaySceneDelegate` clears its reference to the interface controller in the [`templateApplicationScene(_:didDisconnectInterfaceController:)`](./cptemplateapplicationscenedelegate/templateapplicationscene%28_,diddisconnectinterfacecontroller%29.md) method:

```swift
func templateApplicationScene(_ templateApplicationScene: CPTemplateApplicationScene,
                              didDisconnectInterfaceController interfaceController: CPInterfaceController) {
    self.interfaceController = nil
    CarPlayEventLogger.shared.log("CarPlay disconnected")
}
```

## Listen for audio manager changes

People can start, pause, or skip an audio file from several places, including the CarPlay list, the Now Playing template, or the sample’s iOS app. To manage sound playback for both the iPhone interface and the CarPlay scene, the sample app implements `AudioManager`. Whenever someone starts, pauses, or skips a sound, the `nowPlaying`, `isPlaying`, and `elapsedTime` properties of `AudioManager` change. These properties also update continuously while a sound plays.

The sample app updates the list items and the featured header when those properties change. To keep them in sync, `CarPlaySceneDelegate` observes those properties in `startObservingSoundPlayback(items:featured:)`, which it calls after presenting the root template:

```swift
func startObservingSoundPlayback(items: [URL: CPListItem], featured: FeaturedSound?) {
    let playbackChanges = Observations {
        (AudioManager.shared.nowPlaying, AudioManager.shared.isPlaying, AudioManager.shared.elapsedTime)
    }
            
    Task {
        for await _ in playbackChanges {
            for (url, item) in items {
                item.playbackConfiguration = CPPlaybackConfiguration(for: url)
            }
            if let featured {
                featured.update()
            }
            try? await Task.sleep(for: .seconds(1))
        }
    }
}
```

> **Note**: The sample app runs this task until CarPlay disconnects. The sample app then cancels the task, stopping updates because CarPlay no longer displays anything.

## Respond to remote commands

People can play, pause, and skip sounds from CarPlay’s Now Playing template, the iPhone’s Lock Screen, or Control Center — the same commands work in all three places. The sample app publishes these transport commands once using the [Now Playing](../NowPlaying/NowPlaying.md) framework instead of handling each place separately. Publishing registers an app’s media session with the system, so the system can show playback controls in all three places and run the app’s command closures when someone uses one.

The sample app registers `AudioManager` by creating a [`MediaSession`](../NowPlaying/mediasession.md) with it. To provide its commands, `AudioManager` conforms to [`MediaSessionRepresentable`](../NowPlaying/mediasessionrepresentable.md) and declares the commands it supports:

```swift
var commands: [MediaCommand] {
    [
        .play { [weak self] in self?.togglePlayPause() },
        .pause { [weak self] in self?.pausePlayback() },
        .togglePlayPause { [weak self] in self?.togglePlayPause() },
        .previous { [weak self] in self?.playPrevious() },
        .next { [weak self] in self?.playNext() }
    ]
}
```

The `.previous` and `.next` commands provide the Previous and Next buttons.

When someone interacts with a transport button in [`CPNowPlayingTemplate`](./cpnowplayingtemplate.md), CarPlay calls the action closure that the sample app provides for that command. The system calls the same closure when someone uses the matching control on the Lock Screen or in Control Center. For more information about publishing media playback control, see [Publishing media sessions](../NowPlaying/publishing-media-sessions.md).

## Configure the mini player

CarPlay provides a system mini player that appears above templates while a sound plays and the Now Playing template isn’t on screen. CarPlay displays the mini player when the Now Playing template’s [`allowsMiniPlayer`](./cpnowplayingtemplate/allowsminiplayer.md) property is `true`. The sample app starts with the mini player visible, and it provides a setting that lets people show or hide it. To store that choice, the sample app provides a custom class, `SettingsStore`, with an `isMiniPlayerVisible` property. It also creates a Mini Player row in its settings list to change it:

```swift
static func makeMiniPlayerRow() -> CPListItem {
    let item = CPListItem(text: "Mini Player", detailText: Self.miniPlayerDetailText)
    item.setAccessoryImage(Self.miniPlayerAccessoryImage)
        
    item.handler = { [weak item] _, completion in
        SettingsStore.shared.isMiniPlayerVisible.toggle()
        CarPlayEventLogger.shared.log("Mini player \(SettingsStore.shared.isMiniPlayerVisible ? "visible" : "hidden")")
            
        item?.setDetailText(Self.miniPlayerDetailText)
        item?.setAccessoryImage(Self.miniPlayerAccessoryImage)
        completion()
    }
    return item
}
```

When someone selects the row, its closure toggles the app-specific `isMiniPlayerVisible` setting. The setting then immediately updates the Now Playing template’s `allowsMiniPlayer` property:

```swift
@MainActor
final class SettingsStore {
    static let shared = SettingsStore()

    var isMiniPlayerVisible: Bool {
        didSet {
            CPNowPlayingTemplate.shared.allowsMiniPlayer = isMiniPlayerVisible
        }
    }

    private init() {
        self.isMiniPlayerVisible = true
    }
}
```

The sample app applies the current setting in the [`templateApplicationScene(_:didConnect:)`](./cptemplateapplicationscenedelegate/templateapplicationscene%28_,didconnect%29.md) method each time CarPlay connects. It doesn’t persist the setting between launches — `isMiniPlayerVisible` applies only to the current session.

## Respond to Siri requests

People in a vehicle can ask Siri to play a sound without touching the CarPlay screen. The sample app connects those requests to the same playback that CarPlay uses, so a sound that Siri starts appears in the CarPlay list. The sample app uses App Intents to handle these requests. For more information, see [Adopting App Intents to support system experiences](../AppIntents/adopting-app-intents-to-support-system-experiences.md), [Audio](../AppIntents/app-schema-domain-audio.md), and [`CSSearchableIndex`](../CoreSpotlight/cssearchableindex.md).

When someone asks Siri to play a sound, the system runs the sample app’s `PlayAudioIntent`, an [`AudioPlaybackIntent`](../AppIntents/audioplaybackintent.md) that adopts the audio domain’s `playAudio` schema. The sample app’s `perform()` method finds the sound and passes it to the `play(_:)` method of its `AudioManager`. Siri and Apple Intelligence don’t play the audio themselves:

```swift
@MainActor
func perform() async throws -> some IntentResult {
    let entity: AmbientSoundEntity
    switch audioEntity {
    case .ambientSound(let sound):
        entity = sound
    }
    guard let url = entity.url else {
        throw PlayAudioError.soundUnavailable
    }
    await AudioManager.shared.play(url)
    return .result()
}
```

The CarPlay scene observes `AudioManager`, so a sound that Siri starts updates the list items and the featured header the same way as a sound someone selects in the list. Apple Intelligence can also suggest sounds that someone plays in the car. Each time the sample app starts a new sound, it donates a `PlayAudioIntent` to the system so Apple Intelligence and Siri can suggest the sound later. The sample app donates every sound that starts through `play(_:)`, including sounds that Siri, the CarPlay list, and the Next and Previous transport controls start:

```swift
private func donatePlayAudioIntent(for url: URL) {
    let intent = PlayAudioIntent()
    intent.audioEntity = .ambientSound(AmbientSoundEntity(url: url))
    Task { [logger] in
        do {
                try await intent.donate()
        } catch {
                logger.error("Failed to donate PlayAudioIntent for \"\(url.title)\": \(error.localizedDescription)")
        }
    }
}
```

## See Also

### Essentials
- [CarPlay Audio App](../BundleResources/entitlements/com.apple.developer.carplay-audio.md)
  A Boolean value that indicates whether the CarPlay app plays audio.


---

*[View on Apple Developer](https://developer.apple.com/documentation/carplay/integrating-your-audio-app-with-carplay)*
# Configuring the Now Playing interface for your app

**Framework**: CarPlay  
**Role**: Article

Configure the Now Playing interface with controls that manage playback or show sporting event information.

## Overview

The Now Playing interface shows information about the currently playing audio or video content and contains controls to manage playback behaviors. The system manages the appearance and behavior of the interface, and your app provides the content to play and other app-specific elements. From the CarPlay Home Screen, people run the Now Playing app to display this interface. Your app can also display the interface by configuring and presenting the [`CPNowPlayingTemplate`](./cpnowplayingtemplate.md) object.

Add support for the Now Playing interface if you implement an audio, video, communication, or public safety app that plays audio or video content. The system provides each app with a single [`CPNowPlayingTemplate`](./cpnowplayingtemplate.md) object, which you configure with your app’s custom controls. For example, you can add controls to shuffle or repeat audio tracks. If your app plays audio from sporting events, you can also reconfigure the Now Playing interface to show information about an event.

## Provide audio playback information to the system

The system’s Now Playing interface allows people to see what content is playing, and to start, stop, or modify playback. The Now Playing interface is a shared interface available in several places, including the Lock Screen on iOS and the Now Playing app in CarPlay. Because it’s a shared resource, apps advertise their content to the system using the types of the [Now Playing](../NowPlaying/NowPlaying.md) framework. When an app’s content plays, the system uses these types to keep the content of its Now Playing interfaces up to date.

To play audio or video, you have to create objects to manage content and the playback process. In these objects, add support for the [`MediaSessionRepresentable`](../NowPlaying/mediasessionrepresentable.md) protocol, which specifies the content you play and the playback commands you support. The Now Playing interface pulls information about the current tracks from the [`content`](../NowPlaying/mediasessionrepresentable/content.md) property you add to your custom type. Similarly, interactions with controls in the Now Playing interface trigger calls to the code you provide in the [`commands`](../NowPlaying/mediasessionrepresentable/commands.md) property. For example, the system uses these commands to start and stop playback.

> **Note**: If your app runs on iOS 26 and earlier, you can use the [Media Player](../MediaPlayer/MediaPlayer.md) framework to provide Now Playing information.

For information about how to add support for the Now Playing framework to your custom audio objects, see [Publishing media sessions](../NowPlaying/publishing-media-sessions.md).

## Configure the Now Playing template at app launch

The system can display the Now Playing interface at any time, including when your app isn’t running. Make sure your app’s version of this interface is ready at all times, and keep the interface updated while your app plays content. When CarPlay loads your app’s main scene, perform the following steps in addition to configuring your app’s root template:

- Retrieve the shared [`CPNowPlayingTemplate`](./cpnowplayingtemplate.md) object and configure it with the controls you support.
- Configure the audio objects that manage your app’s audio content.

Configuring the [`CPNowPlayingTemplate`](./cpnowplayingtemplate.md) object at launch time ensures that your app’s version of that interface is ready when the system needs it. Configure the template with the controls you support, set up observers, and configure any other properties to reflect your app’s features. To specify the track information for the Now Playing interface, create and configure your app’s audio objects, which provde that information with the help of the [Now Playing](../NowPlaying/NowPlaying.md) framework.

## Synchronize the audio state of your iOS and CarPlay apps

Your iOS and CarPlay app share media state, and changes to one affect the other. Someone who starts playing music in their car might transition that music to their iPhone when they reach their destination. Similarly, someone listening to a podcast on their iPhone might want to finish listening to it when they get in their car. To ensure a smooth transfer when using your app, make sure both apps reflect the last-played content at all times.

Use the same audio objects in your iOS and CarPlay apps, and save your app’s audio state to disk when it transitions to the background. Save information about queued tracks, the currently playing track, and playback progress, which you can use to reconfigure your audio objects again. In addition, save any state information you need to reconfigure the [`CPNowPlayingTemplate`](./cpnowplayingtemplate.md) object. For example, if you display a shuffle button in the Now Playing interface, save your app’s current shuffle settings. The next time you configure the template, set the state of app-specific controls using the saved values.

For an example of how to implement audio objects in a CarPlay app, see [Integrating CarPlay with Your Music App](./integrating-carplay-with-your-music-app.md).

## Configure the Now Playing interface for sporting events

If your app plays live or pre-recorded audio from a sporting event, you can configure your app’s [`CPNowPlayingTemplate`](./cpnowplayingtemplate.md) object to show event-specific details. The Now Playing interface’s default mode configures the interface for music, and displays information about the current artist or album. Changing the current mode reconfigures the interface to display a different set of information. For example, changing to sports mode displays information about the teams, score, and status of a sporting event.

> **Note**: You can also layer sports information on top of a [`CPThumbnailImage`](./cpthumbnailimage.md) type you add to your app’s list interfaces.

To configure the Now Playing interface for sports mode, create and configure a [`CPNowPlayingModeSports`](./cpnowplayingmodesports.md) object and assign it to the [`nowPlayingMode`](./cpnowplayingtemplate/nowplayingmode.md) property of the shared [`CPNowPlayingTemplate`](./cpnowplayingtemplate.md) object. During creation of the [`CPNowPlayingModeSports`](./cpnowplayingmodesports.md) object, specify information about the teams and the current state of the event. Each team object contains a team’s name, its logo, its standings, and its score in the current event. The event status contains information that’s not specific to one team. For example, the event status for a hockey game might include information about the current period and whether one team is on a power play. Similarly, the event status for a baseball game might include inning information, the number of outs, the pitch information to the current batter, and more. If the event has a game clock, the event status also contains the current clock information.

The following example configures the Now Playing interface to display a sporting event between two teams. The logo for each team contains a shortened version of the team’s full name. If you have an image with the team’s logo, you can provide that instead. You also specify each team’s current score in the team object. The event features two 15-minute periods, so the code sets the initial value of the clock to 15 minutes and starts it running.

```swift
    func configureCatVersusDogMatch() {
        let catLogo = CPNowPlayingSportsTeamLogo(teamInitials: "Cat")
        let dogLogo = CPNowPlayingSportsTeamLogo(teamInitials: "Dog")
        
        let catTeam = CPNowPlayingSportsTeam(name: "The Cats", logo: catLogo, teamStandings: nil, eventScore: "3", possessionIndicator: nil, favorite: true)
        let dogTeam = CPNowPlayingSportsTeam(name: "The Dogs", logo: dogLogo, teamStandings: nil, eventScore: "1", possessionIndicator: nil, favorite: false)
        
        let clock = CPNowPlayingSportsClock(timeRemaining: 15 * 60, paused: false) // 15 minutes.
        let status = CPNowPlayingSportsEventStatus(eventStatusText: ["Time - “, “Period 2”], eventStatusImage: nil, eventClock: clock)
        let mode = CPNowPlayingModeSports(leftTeam: catTeam, rightTeam: dogTeam, eventStatus: status, backgroundArtwork: nil)
        
        CPNowPlayingTemplate.shared.nowPlayingMode = mode
    }
```

During a sporting event, update the [`CPNowPlayingModeSports`](./cpnowplayingmodesports.md) object when the score changes, or when you need to refresh the event status. Assigning a new mode object to the Now Playing template updates the displayed information. When the event has a game clock, make sure to set the clock’s value to the amount of time remaining in the match.

When you create a [`CPNowPlayingSportsClock`](./cpnowplayingsportsclock.md) object with the `paused` parameter set to `false`, CarPlay starts the game clock when you assign the mode object to the [`CPNowPlayingTemplate`](./cpnowplayingtemplate.md). A running clock counts up or down automatically, and CarPlay updates the Now Playing interface to match. When the game clock starts or stops, configure a new [`CPNowPlayingSportsClock`](./cpnowplayingsportsclock.md) object with the current clock value and paused state, and update the now playing template. For example, if a team takes a time out with eight minutes left to play in a period, set the time value to `8 * 60`. When the game clock resumes, update the [`CPNowPlayingSportsClock`](./cpnowplayingsportsclock.md) object again to start the clock running.

## See Also

### Now playing
- [class CPNowPlayingTemplate](./cpnowplayingtemplate.md)
  A shared system template that shows the currently selected audio content and offers controls to manage playback.
- [protocol CPNowPlayingTemplateObserver](./cpnowplayingtemplateobserver.md)
  Methods for responding to interactions with buttons in the Now Playing template.
- [Now Playing supporting types](./now-playing-support.md)
  Add Now Playing buttons to your interface and configure overlays with sports information.


---

*[View on Apple Developer](https://developer.apple.com/documentation/carplay/configuring-the-now-playing-interface-for-your-app)*
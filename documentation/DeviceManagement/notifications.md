# Notifications

**Framework**: Device Management  
**Kind**: dictionary  
**Role**: Device Management Profile

The payload that configures notifications.

**Availability**:
- iOS 9.3+
- iPadOS 9.3+
- Mac Catalyst 9.3+
- macOS 10.15+

## Declaration

```
object Notifications
```

## Discussion

Specify `com.apple.notificationsettings` as the payload type.

### Profile availability

|  |  |
| --- | --- |
| Device channel | iOS, macOS, Shared iPad |
| User channel | macOS, Shared iPad |
| Allow manual install | iOS, macOS |
| Requires supervision | iOS |
| Requires user-approved MDM | N/A |
| Allowed in user enrollment | N/A |
| Allow multiple payloads | macOS |

### Profile example

```plist
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>PayloadContent</key>
    <array>
        <dict>
            <key>NotificationSettings</key>
            <array>
                <dict>
                    <key>AlertType</key>
                    <integer>0</integer>
                    <key>BundleIdentifier</key>
                    <string>com.apple.mobilemail</string>
                    <key>NotificationsEnabled</key>
                    <false/>
                    <key>ShowInLockScreen</key>
                    <true/>
                </dict>
            </array>
            <key>PayloadIdentifier</key>
            <string>com.example.mynotificationspayload</string>
            <key>PayloadType</key>
            <string>com.apple.notificationsettings</string>
            <key>PayloadUUID</key>
            <string>d1cc23d9-f482-40c5-b7b1-332149659986</string>
            <key>PayloadVersion</key>
            <real>1</real>
        </dict>
    </array>
    <key>PayloadDisplayName</key>
    <string>Notification</string>
    <key>PayloadIdentifier</key>
    <string>com.example.myprofile</string>
    <key>PayloadType</key>
    <string>Configuration</string>
    <key>PayloadUUID</key>
    <string>2bb0ab2e-1e0a-4c03-a662-b4ee2ffe224a</string>
    <key>PayloadVersion</key>
    <integer>1</integer>
</dict>
</plist>
```

## Topics

### Objects
- [object Notifications.NotificationSettingsItem](./notifications/notificationsettingsitem.md)
  The notification settings dictionary.

## Properties

- `NotificationSettings` ([Notifications.NotificationSettingsItem]) *(required)*: An array of notification settings dictionaries.

## See Also

### User experience
- [object Accessibility](./accessibility.md)
  The payload that configures the accessibility features of the device.
- [object Desktop](./desktop.md)
  The payload that configures the desktop wallpaper.
- [object Dock](./dock.md)
  The payload that configures the Dock.
- [object Finder](./finder.md)
  The payload that configures Finder settings.
- [object HomeScreenLayout](./homescreenlayout.md)
  The payload that configures the Home Screen layout.
- [object ManagedMenuExtras](./managedmenuextras.md)
  The payload that configures menu extras.
- [object ScreensaverUser](./screensaveruser.md)
  The payload that configures a user’s screen saver settings.
- [object SetupAssistant](./setupassistant.md)
  The payload that configures Setup Assistant settings.
- [object TimeMachine](./timemachine.md)
  The payload that configures Time Machine.


---

*[View on Apple Developer](https://developer.apple.com/documentation/devicemanagement/notifications)*
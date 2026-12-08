# AEAssessmentParticipantConfiguration

**Framework**: Automatic Assessment Configuration  
**Kind**: class  
**Role**: Class

Configuration information for an app that’s available during an assessment.

**Availability**:
- iOS 15.0+
- iPadOS 15.0+
- Mac Catalyst 15.0+
- macOS 12.0+

## Declaration

```swift
class AEAssessmentParticipantConfiguration
```

```objc
@interface AEAssessmentParticipantConfiguration : NSObject
```

## Overview

Use an instance of this class to configure the properties of an app that you allow to run during an assessment. Associate the participant configuration with an app (an [`AEAssessmentApplication`](./aeassessmentapplication.md) instance) when you call the [`setConfiguration(_:for:)`](./aeassessmentconfiguration/setconfiguration%28_,for%29-2tjgb.md) method of a session configuration.

## Topics

### Creating participant configuration instances
- [init()](./aeassessmentparticipantconfiguration/init%28%29.md)
  Initializes an assessment participant configuration instance.
- [class func new() -> Self](./aeassessmentparticipantconfiguration/new%28%29.md)
  Creates a new assessment participant configuration instance.
### Allowing network access
- [var allowsNetworkAccess: Bool](./aeassessmentparticipantconfiguration/allowsnetworkaccess.md)
  A Boolean that indicates whether an app can access network resources during an assessment.
### Instance Properties
- [var allowedMenuItemLanguages: Set<Locale.Language>](./aeassessmentparticipantconfiguration/allowedmenuitemlanguages.md)
  The set of languages for which allowed menu items have been configured.
- [var configurationInfo: [String : Any]](./aeassessmentparticipantconfiguration/configurationinfo.md)
- [var isRequired: Bool](./aeassessmentparticipantconfiguration/isrequired.md)
- [allowedMenuItemLanguageIdentifiers](./aeassessmentparticipantconfiguration/allowedmenuitemlanguageidentifiers.md)
  The set of language identifiers for which allowed menu items have been configured.
### Instance Methods
- [func allowedMenuItems(for: Locale.Language) -> Set<String>?](./aeassessmentparticipantconfiguration/allowedmenuitems%28for%29.md)
  Returns the set of allowed menu item titles for the given language, or `nil` if no items have been configured for that language.
- [func setAllowedMenuItems(Set<String>?, for: Locale.Language)](./aeassessmentparticipantconfiguration/setallowedmenuitems%28_,for%29.md)
  Sets the allowed menu item titles for the given language.
- [- allowedMenuItemsForLanguageIdentifier:](./aeassessmentparticipantconfiguration/allowedmenuitemsforlanguageidentifier_.md)
  Returns the set of allowed menu item titles for the given language identifier, or `nil` if no items have been configured for that identifier.
- [- setAllowedMenuItems:forLanguageIdentifier:](./aeassessmentparticipantconfiguration/setallowedmenuitems_forlanguageidentifier_.md)
  Sets the allowed menu item titles for the given language identifier.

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

## See Also

### Allowing access to other apps
- [func setConfiguration(AEAssessmentParticipantConfiguration, for: AEAssessmentApplication)](./aeassessmentconfiguration/setconfiguration%28_,for%29-2tjgb.md)
  Adds an app to the list of apps available during an assessment.
- [var configurationsByApplication: [AEAssessmentApplication : AEAssessmentParticipantConfiguration]](./aeassessmentconfiguration/configurationsbyapplication.md)
  The collection of apps available during an assessment, along with their associated configurations.
- [func remove(AEAssessmentApplication)](./aeassessmentconfiguration/remove%28_%29-313bq.md)
  Removes the availability of a previously allowed app.
- [var mainParticipantConfiguration: AEAssessmentParticipantConfiguration](./aeassessmentconfiguration/mainparticipantconfiguration.md)
  The app-specific configuration for the app that invokes the assessment.
- [class AEAssessmentApplication](./aeassessmentapplication.md)
  A representation of an app that users can access during an assessment.


---

*[View on Apple Developer](https://developer.apple.com/documentation/automaticassessmentconfiguration/aeassessmentparticipantconfiguration)*
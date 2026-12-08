# configurationsByApplication

**Framework**: Automatic Assessment Configuration  
**Kind**: property  
**Role**: Instance Property

The collection of apps available during an assessment, along with their associated configurations.

**Availability**:
- iOS 17.5+
- iPadOS 17.5+
- Mac Catalyst 15.0+
- macOS 12.0+

## Declaration

```swift
var configurationsByApplication: [AEAssessmentApplication : AEAssessmentParticipantConfiguration] { get }
```

```objc
@property (nonatomic, copy, readonly) NSDictionary<AEAssessmentApplication *,AEAssessmentParticipantConfiguration *> * configurationsByApplication;
```

## Discussion

Access this property to get a list of the currently allowed secondary apps and their individual configurations. Add apps to the list by calling the [`setConfiguration(_:for:)`](./setconfiguration%28_,for%29-2tjgb.md) method. Remove them from the list by calling the [`remove(_:)`](./remove%28_%29-313bq.md) method.

## See Also

### Allowing access to other apps
- [func setConfiguration(AEAssessmentParticipantConfiguration, for: AEAssessmentApplication)](./setconfiguration%28_,for%29-2tjgb.md)
  Adds an app to the list of apps available during an assessment.
- [func remove(AEAssessmentApplication)](./remove%28_%29-313bq.md)
  Removes the availability of a previously allowed app.
- [var mainParticipantConfiguration: AEAssessmentParticipantConfiguration](./mainparticipantconfiguration.md)
  The app-specific configuration for the app that invokes the assessment.
- [class AEAssessmentApplication](../aeassessmentapplication.md)
  A representation of an app that users can access during an assessment.
- [class AEAssessmentParticipantConfiguration](../aeassessmentparticipantconfiguration.md)
  Configuration information for an app that’s available during an assessment.


---

*[View on Apple Developer](https://developer.apple.com/documentation/automaticassessmentconfiguration/aeassessmentconfiguration/configurationsbyapplication)*
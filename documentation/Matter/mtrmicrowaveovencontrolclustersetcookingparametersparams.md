# MTRMicrowaveOvenControlClusterSetCookingParametersParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Set Cooking Parameters command in the Microwave Oven Control cluster, which sets values such as the cook time and power.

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
class MTRMicrowaveOvenControlClusterSetCookingParametersParams
```

```objc
@interface MTRMicrowaveOvenControlClusterSetCookingParametersParams : NSObject
```

## Topics

### Instance Properties
- [var cookMode: NSNumber?](./mtrmicrowaveovencontrolclustersetcookingparametersparams/cookmode.md)
- [var cookTime: NSNumber?](./mtrmicrowaveovencontrolclustersetcookingparametersparams/cooktime.md)
- [var powerSetting: NSNumber?](./mtrmicrowaveovencontrolclustersetcookingparametersparams/powersetting.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrmicrowaveovencontrolclustersetcookingparametersparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var startAfterSetting: NSNumber?](./mtrmicrowaveovencontrolclustersetcookingparametersparams/startaftersetting.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrmicrowaveovencontrolclustersetcookingparametersparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrmicrowaveovencontrolclustersetcookingparametersparams)*
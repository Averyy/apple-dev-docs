# init(responseValue:)

**Framework**: Matter  
**Kind**: init  
**Role**: Initializer

Creates an instance from a response-value dictionary.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+
- Mac Catalyst 17.0+
- macOS 14.0+
- tvOS 17.0+
- visionOS 1.0+
- watchOS 10.0+

## Declaration

```swift
init(responseValue: [String : Any]) throws
```

```objc
- (instancetype) initWithResponseValue:(NSDictionary<NSString *,id> *) responseValue error:(NSError **) error;
```

## Discussion

This initializer fails and reports an error if the response-value dictionary isn’t a data response for this command, or if the data doesn’t match the command’s schema.

> **Throws**: An error if the dictionary is not a data response for this command, or does not match the command’s schema.

## Parameters

- `responseValue`: A response-value dictionary of the kind that [`MTRDeviceResponseHandler`](../mtrdeviceresponsehandler.md) receives.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrotasoftwareupdateproviderclusterapplyupdateresponseparams-36zc9/init(responsevalue:))*
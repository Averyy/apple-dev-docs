# init(responseValue:)

**Framework**: Matter  
**Kind**: init  
**Role**: Initializer

Creates an instance from a response-value dictionary.

**Availability**:
- iOS 17.4+
- iPadOS 17.4+
- Mac Catalyst 17.4+
- macOS 14.4+
- tvOS 17.4+
- visionOS 1.1+
- watchOS 10.4+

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrrvcoperationalstateclusteroperationalcommandresponseparams/init(responsevalue:))*
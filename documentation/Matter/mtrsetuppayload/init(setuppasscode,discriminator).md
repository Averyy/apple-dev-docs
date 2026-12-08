# init(setupPasscode:discriminator:)

**Framework**: Matter  
**Kind**: init  
**Role**: Initializer

Initialize an MTRSetupPayload with the given passcode and discriminator. This will pre-set version, product id, and vendor id to 0.

**Availability**:
- iOS 16.2+
- iPadOS 16.2+
- Mac Catalyst 16.2+
- macOS 13.1+
- tvOS 16.2+
- visionOS 1.0+
- watchOS 9.2+

## Declaration

```swift
init(setupPasscode: NSNumber, discriminator: NSNumber)
```

```objc
- (instancetype) initWithSetupPasscode:(NSNumber *) setupPasscode discriminator:(NSNumber *) discriminator;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrsetuppayload/init(setuppasscode:discriminator:))*
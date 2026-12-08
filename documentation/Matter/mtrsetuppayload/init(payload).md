# init(payload:)

**Framework**: Matter  
**Kind**: init  
**Role**: Initializer

Initializes the payload object from the provide QR Code or Manual Pairing Code string. Returns nil if the payload is not valid.

**Availability**:
- iOS 17.6+
- iPadOS 17.6+
- Mac Catalyst 17.6+
- macOS 14.6+
- tvOS 17.6+
- visionOS 1.0+
- watchOS 10.6+

## Declaration

```swift
init?(payload: String)
```

```objc
- (instancetype) initWithPayload:(NSString *) payload;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrsetuppayload/init(payload:))*
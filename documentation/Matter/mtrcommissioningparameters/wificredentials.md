# wifiCredentials

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

The Wi-Fi Credentials.  Allowed to be nil or 0-length data for an open network, as long as wifiSSID is not nil.

**Availability**:
- iOS 16.1+
- iPadOS 16.1+
- Mac Catalyst 16.1+
- macOS 13.0+
- tvOS 16.1+
- visionOS 1.0+
- watchOS 9.1+

## Declaration

```swift
var wifiCredentials: Data? { get set }
```

```objc
@property (nonatomic, copy, nullable) NSData * wifiCredentials;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcommissioningparameters/wificredentials)*
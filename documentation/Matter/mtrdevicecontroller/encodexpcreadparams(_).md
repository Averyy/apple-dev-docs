# encodeXPCReadParams(_:)

**Framework**: Matter  
**Kind**: method  
**Role**: Type Method

Returns a serialized read parameter object to send over XPC

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.1+
- macOS 13.0+
- tvOS 16.0+
- visionOS 1.0+
- watchOS 9.0+

## Declaration

```swift
class func encodeXPCReadParams(_ params: MTRReadParams) -> [String : Any]?
```

```objc
+ (NSDictionary<NSString *,id> *) encodeXPCReadParams:(MTRReadParams *) params;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontroller/encodexpcreadparams(_:))*
# decodeXPCSubscribeParams(_:)

**Framework**: Matter  
**Kind**: method  
**Role**: Type Method

Returns a deserialized subscribe parameter object from an object received over XPC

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
class func decodeXPCSubscribeParams(_ params: [String : Any]?) -> MTRSubscribeParams?
```

```objc
+ (MTRSubscribeParams *) decodeXPCSubscribeParams:(NSDictionary<NSString *,id> *) params;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontroller/decodexpcsubscribeparams(_:))*
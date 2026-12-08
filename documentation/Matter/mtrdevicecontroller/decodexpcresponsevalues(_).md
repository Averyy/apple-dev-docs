# decodeXPCResponseValues(_:)

**Framework**: Matter  
**Kind**: method  
**Role**: Type Method

Returns a decoded values object from a values object received from XPC for read, write and command interactions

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
class func decodeXPCResponseValues(_ values: [[String : Any]]?) -> [[String : Any]]?
```

```objc
+ (NSArray<NSDictionary<NSString *,id> *> *) decodeXPCResponseValues:(NSArray<NSDictionary<NSString *,id> *> *) values;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontroller/decodexpcresponsevalues(_:))*
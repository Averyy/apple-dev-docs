# encodeXPCResponseValues(_:)

**Framework**: Matter  
**Kind**: method  
**Role**: Type Method

Returns an encoded values object to send over XPC for read, write and command interactions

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
class func encodeXPCResponseValues(_ values: [[String : Any]]?) -> [[String : Any]]?
```

```objc
+ (NSArray<NSDictionary<NSString *,id> *> *) encodeXPCResponseValues:(NSArray<NSDictionary<NSString *,id> *> *) values;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontroller/encodexpcresponsevalues(_:))*
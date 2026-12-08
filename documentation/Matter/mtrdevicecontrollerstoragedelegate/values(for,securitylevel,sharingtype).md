# values(for:securityLevel:sharingType:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Return all keys and values stored, if any, for the provided controller, in a dictionary. Returns nil if there are no stored values.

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
optional func values(for controller: MTRDeviceController, securityLevel: MTRStorageSecurityLevel, sharingType: MTRStorageSharingType) -> [String : any NSSecureCoding]?
```

```objc
- (NSDictionary<NSString *,id<NSSecureCoding>> *) valuesForController:(MTRDeviceController *) controller securityLevel:(MTRStorageSecurityLevel) securityLevel sharingType:(MTRStorageSharingType) sharingType;
```

## Discussion

securityLevel and sharingType are provided as a hint for the storage delegate to load from the right security level and sharing type, if the implementation stores them separately. If the implementation includes key/value pairs from other security levels or sharing types, they will be ignored by the caller.

The set of classes that might be decoded by this function is available by calling MTRDeviceControllerStorageClasses().


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerstoragedelegate/values(for:securitylevel:sharingtype:))*
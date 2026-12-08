# MTRDeviceControllerStorageDelegate

**Framework**: Matter  
**Kind**: protocol  
**Role**: Protocol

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
protocol MTRDeviceControllerStorageDelegate : NSObjectProtocol
```

```objc
@protocol MTRDeviceControllerStorageDelegate <NSObject>
```

## Topics

### Instance Methods
- [func controller(MTRDeviceController, removeValueForKey: String, securityLevel: MTRStorageSecurityLevel, sharingType: MTRStorageSharingType) -> Bool](./mtrdevicecontrollerstoragedelegate/controller%28_,removevalueforkey,securitylevel,sharingtype%29.md)
  Remove the stored value for the given key.  Returns whether the remove succeeded.
- [func controller(MTRDeviceController, storeValue: any NSSecureCoding, forKey: String, securityLevel: MTRStorageSecurityLevel, sharingType: MTRStorageSharingType) -> Bool](./mtrdevicecontrollerstoragedelegate/controller%28_,storevalue,forkey,securitylevel,sharingtype%29.md)
  Store a value for the given key.  Returns whether the store succeeded.
- [func controller(MTRDeviceController, storeValues: [String : any NSSecureCoding], securityLevel: MTRStorageSecurityLevel, sharingType: MTRStorageSharingType) -> Bool](./mtrdevicecontrollerstoragedelegate/controller%28_,storevalues,securitylevel,sharingtype%29.md)
- [func controller(MTRDeviceController, valueForKey: String, securityLevel: MTRStorageSecurityLevel, sharingType: MTRStorageSharingType) -> (any NSSecureCoding)?](./mtrdevicecontrollerstoragedelegate/controller%28_,valueforkey,securitylevel,sharingtype%29.md)
  Return the stored value for the given key, if any, for the provided controller.  Returns nil if there is no stored value.
- [func values(for: MTRDeviceController, securityLevel: MTRStorageSecurityLevel, sharingType: MTRStorageSharingType) -> [String : any NSSecureCoding]?](./mtrdevicecontrollerstoragedelegate/values%28for,securitylevel,sharingtype%29.md)
  Return all keys and values stored, if any, for the provided controller, in a dictionary. Returns nil if there are no stored values.

## Relationships

### Inherits From
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerstoragedelegate)*
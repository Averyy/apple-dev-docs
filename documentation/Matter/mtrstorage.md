# MTRStorage

**Framework**: Matter  
**Kind**: protocol  
**Role**: Protocol

**Availability**:
- iOS 16.4+
- iPadOS 16.4+
- Mac Catalyst 16.4+
- macOS 13.3+
- tvOS 16.4+
- visionOS 1.0+
- watchOS 9.4+

## Declaration

```swift
protocol MTRStorage : NSObjectProtocol
```

```objc
@protocol MTRStorage <NSObject>
```

## Mentions

- [Onboarding a Matter device](./onboarding-a-matter-device.md)

## Topics

### Instance Methods
- [func removeStorageData(forKey: String) -> Bool](./mtrstorage/removestoragedata%28forkey%29.md)
  Delete the key and corresponding data.  Returns YES if the key was present, NO if the key was not present.
- [func setStorageData(Data, forKey: String) -> Bool](./mtrstorage/setstoragedata%28_,forkey%29.md)
  Set the data for the viven key to the given value.  Returns YES if the key was set successfully, NO otherwise.
- [func storageData(forKey: String) -> Data?](./mtrstorage/storagedata%28forkey%29.md)
  Get the data for the given key.  Returns nil if there is no data for the key.

## Relationships

### Inherits From
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)
### Inherited By
- [MTRPersistentStorageDelegate](./mtrpersistentstoragedelegate.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrstorage)*
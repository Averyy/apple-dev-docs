# setStorageData(_:forKey:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method  
**Required**: Yes

Set the data for the viven key to the given value.  Returns YES if the key was set successfully, NO otherwise.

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
func setStorageData(_ value: Data, forKey key: String) -> Bool
```

```objc
- (BOOL) setStorageData:(NSData *) value forKey:(NSString *) key;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrstorage/setstoragedata(_:forkey:))*
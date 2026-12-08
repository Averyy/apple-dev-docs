# removeStorageData(forKey:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method  
**Required**: Yes

Delete the key and corresponding data.  Returns YES if the key was present, NO if the key was not present.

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
func removeStorageData(forKey key: String) -> Bool
```

```objc
- (BOOL) removeStorageDataForKey:(NSString *) key;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrstorage/removestoragedata(forkey:))*
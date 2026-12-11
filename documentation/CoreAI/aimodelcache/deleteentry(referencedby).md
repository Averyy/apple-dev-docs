# deleteEntry(referencedBy:)

**Framework**: Core AI  
**Kind**: method  
**Role**: Type Method

Deletes a cache entry referenced by bookmark data.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+
- watchOS 27.0+

## Declaration

```swift
static func deleteEntry(referencedBy bookmark: Data) throws
```

## Discussion

Use this method to delete a cache entry referenced by bookmark data previously obtained from `AIModel.bookmarkData`. Because bookmark data encodes both the specific cache instance and the entry within it, this method is static and requires no cache instance to call.

> **Note**: If no [`AIModel`](../aimodel.md) instance currently references the entry, deletion happens immediately. Otherwise, an error is thrown. Deletion can only occur for an entry when the last [`AIModel`](../aimodel.md) releases it.

## Parameters

- `bookmark`: Data previously obtained from `AIModel.bookmarkData`.

## See Also

### Deleting cache entries
- [func deleteEntry(for: URL, options: SpecializationOptions) throws](./deleteentry%28for,options%29.md)
  Deletes the cache entry for a specific model and specialization options combination.
- [func deleteEntries(for: URL) throws](./deleteentries%28for%29.md)
  Deletes all cache entries for a specific model, regardless of specialization options.
- [func deleteAll() throws](./deleteall%28%29.md)
  Deletes all entries in the cache.


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/aimodelcache/deleteentry(referencedby:))*
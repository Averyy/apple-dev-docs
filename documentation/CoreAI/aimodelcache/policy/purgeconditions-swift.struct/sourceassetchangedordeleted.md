# sourceAssetChangedOrDeleted

**Framework**: Core AI  
**Kind**: property  
**Role**: Type Property

A condition that allows purging when the source model changes or no longer exists.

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
static let sourceAssetChangedOrDeleted: AIModelCache.Policy.PurgeConditions
```

## Discussion

This option allows the system to delete a specialized asset when the `.aimodel` the asset derives from changes or no longer exists.

## See Also

### Identifying purge conditions
- [static let storagePressure: AIModelCache.Policy.PurgeConditions](./storagepressure.md)
  A condition that allows purging under device storage pressure.


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/aimodelcache/policy/purgeconditions-swift.struct/sourceassetchangedordeleted)*
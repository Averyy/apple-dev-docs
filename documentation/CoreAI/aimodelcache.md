# AIModelCache

**Framework**: Core AI  
**Kind**: class  
**Role**: Class

A cache that stores the specialized model artifacts for inference.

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
final class AIModelCache
```

## Mentions

- [Managing model specialization and caching](./managing-model-specialization-and-caching.md)

## Overview

The cache holds the optimized, device-specific artifacts that [`AIModel`](./aimodel.md) loads to execute its inference functions. Each cache entry contains a specialized asset formed from a specific `.aimodel` or `.aimodelc` and [`SpecializationOptions`](./specializationoptions.md) combination.

## Topics

### Accessing the default cache
- [static let `default`: AIModelCache](./aimodelcache/default.md)
  The shared cache scoped to your app bundle.
### Creating a shared cache
- [init?(appGroup: String)](./aimodelcache/init%28appgroup%29.md)
  Creates a cache that shares specialized assets across an app group.
### Loading a specialized model
- [func model(for: URL, options: SpecializationOptions) throws -> AIModel?](./aimodelcache/model%28for,options%29.md)
  Returns a previously specialized model from the cache, if available.
### Deleting cache entries
- [func deleteEntry(for: URL, options: SpecializationOptions) throws](./aimodelcache/deleteentry%28for,options%29.md)
  Deletes the cache entry for a specific model and specialization options combination.
- [func deleteEntries(for: URL) throws](./aimodelcache/deleteentries%28for%29.md)
  Deletes all cache entries for a specific model, regardless of specialization options.
- [func deleteAll() throws](./aimodelcache/deleteall%28%29.md)
  Deletes all entries in the cache.
- [static func deleteEntry(referencedBy: Data) throws](./aimodelcache/deleteentry%28referencedby%29.md)
  Deletes a cache entry referenced by bookmark data.
### Controlling cache persistence
- [AIModelCache.Policy](./aimodelcache/policy.md)
  A policy that controls when the system purges specialized assets from a cache.

## Relationships

### Conforms To
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Configuration
- [Managing model specialization and caching](./managing-model-specialization-and-caching.md)
  Configure model specialization, manage cached assets, and reduce your app’s storage footprint.
- [Compiling Core AI models ahead of time](./compiling-core-ai-models-ahead-of-time.md)
  Reduce on-device specialization time by compiling Core AI models at build time.
- [enum ComputeUnitKind](./computeunitkind.md)
  A type of hardware compute unit available for model inference.
- [struct SpecializationOptions](./specializationoptions.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/aimodelcache)*
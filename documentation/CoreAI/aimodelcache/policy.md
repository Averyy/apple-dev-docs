# AIModelCache.Policy

**Framework**: Core AI  
**Kind**: struct  
**Role**: Structure

A policy that controls when the system purges specialized assets from a cache.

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
struct Policy
```

## Mentions

- [Managing model specialization and caching](../managing-model-specialization-and-caching.md)

## Overview

Defines the conditions under which the system may purge specialized assets in an [`AIModelCache`](../aimodelcache.md).

> **Note**: Regardless of policy, the system always purges assets when the OS updates, as specialized assets are OS-version specific.

## Topics

### Using preset policies
- [static let `default`: AIModelCache.Policy](./policy/default.md)
  A policy that marks specialized assets as purgeable.
- [static let persistent: AIModelCache.Policy](./policy/persistent.md)
  A policy that prevents automatic purging of specialized assets.
### Creating a custom policy
- [init(purgeConditions: AIModelCache.Policy.PurgeConditions)](./policy/init%28purgeconditions%29.md)
  Creates a policy with the specified purge conditions.
### Inspecting a policy
- [var purgeConditions: AIModelCache.Policy.PurgeConditions](./policy/purgeconditions-swift.property.md)
  The conditions under which the system may purge specialized assets.
### Describing purge conditions
- [AIModelCache.Policy.PurgeConditions](./policy/purgeconditions-swift.struct.md)
  A set of conditions that determine when the system purges specialized assets.

## Relationships

### Conforms To
- [Decodable](../../Swift/decodable.md)
- [Encodable](../../Swift/encodable.md)
- [Equatable](../../Swift/equatable.md)
- [Hashable](../../Swift/hashable.md)
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/aimodelcache/policy)*
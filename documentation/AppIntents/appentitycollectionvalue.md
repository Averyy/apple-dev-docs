# AppEntityCollectionValue

**Framework**: App Intents  
**Kind**: protocol  
**Role**: Protocol

An intent value that holds multiple app entities of the same type.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- tvOS 27.3+
- visionOS 27.3+
- watchOS 27.3+

## Declaration

```swift
protocol AppEntityCollectionValue : _IntentValue
```

## Overview

Arrays and sets of entities, and [`EntityCollection`](./entitycollection.md), conform to this protocol. Use it to accept any of them, such as for the [`target`](./deleteintent/target-1cesv.md) of a delete intent.

## Relationships

### Conforming Types
- [EntityCollection](./entitycollection.md)

## See Also

### Entity collections
- [struct EntityCollection](./entitycollection.md)
  An array of entity identifiers that you use to improve the efficiency of operations involving large numbers of entities.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appintents/appentitycollectionvalue)*
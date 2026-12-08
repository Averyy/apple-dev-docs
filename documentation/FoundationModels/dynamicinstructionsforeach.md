# DynamicInstructionsForEach

**Framework**: Foundation Models  
**Kind**: struct  
**Role**: Structure

Dynamic instructions that produce content for each element of a collection.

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
struct DynamicInstructionsForEach<Data, ID, Content> where Data : RandomAccessCollection, ID : Hashable, Content : DynamicInstructions
```

## Overview

Don’t use this type directly. Instead, use [`DynamicInstructions.ForEach`](./dynamicinstructions/foreach.md) within the `body` of your [`DynamicInstructions`](./dynamicinstructions.md).

## Topics

### Creating an instance
- [init(Data, content: (Data.Element) -> Content)](./dynamicinstructionsforeach/init%28_,content%29.md)
  Creates dynamic instructions that produce content for each element of an identifiable collection.
- [init(Data, id: KeyPath<Data.Element, ID>, content: (Data.Element) -> Content)](./dynamicinstructionsforeach/init%28_,id,content%29.md)
  Creates dynamic instructions that produce content for each element of a collection.

## Relationships

### Conforms To
- [DynamicInstructions](./dynamicinstructions.md)

## See Also

### Adding content in a loop
- [DynamicInstructions.ForEach](./dynamicinstructions/foreach.md)
  A shorthand for producing content for each element of a collection.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/dynamicinstructionsforeach)*
# onDropSessionUpdated(_:)

**Framework**: SwiftUI  
**Kind**: method  
**Role**: Instance Method

Specifies an action to perform on each update of an ongoing drop operation activated by `dropDestination(_:)` or other drop modifiers.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 26.0+
- visionOS 27.0+

## Declaration

```swift
nonisolated
func onDropSessionUpdated(_ onUpdate: @escaping (DropSession) -> Void) -> some View
```

## Discussion

The `onUpdate` closure is called when the closest drop session in the child view hierarchy becomes active.

## See Also

### Drag and drop
- [func dragConfiguration(DragConfiguration) -> some View](./dragconfiguration%28_%29.md)
  Configures a drag session.
- [func dragContainer(for:in:_:)](./dragcontainer%28for,in,_%29.md)
  A container with draggable views where the drag payload is based on multiple identifiers of dragged items.
- [func dragContainer(for:itemID:in:_:)](./dragcontainer%28for,itemid,in,_%29.md)
  A container with draggable views.
- [func dragContainerSelection<ItemID>(@autoclosure () -> Array<ItemID>, containerNamespace: Namespace.ID?) -> some View](./dragcontainerselection%28_,containernamespace%29.md)
  Provides multiple item selection support for drag containers.
- [func dragPreviewsFormation(DragDropPreviewsFormation) -> some View](./dragpreviewsformation%28_%29.md)
  Describes the way dragged previews are visually composed.
- [func draggable(_:)](./draggable%28_%29.md)
  Activates this view as the source of a drag and drop operation, preserving the identifier of the dragged item.
- [func draggable(_:preview:)](./draggable%28_,preview%29.md)
  Activates this view as the source of a drag and drop operation with a custom preview, preserving the identifier of the dragged item.
- [func draggable<Item>(@autoclosure () -> Item, containerNamespace: Namespace.ID) -> some View](./draggable%28_,containernamespace%29.md)
  Activates this view as the source of a drag and drop operation, preserving the identifier of the dragged item.
- [func draggable<Item, Preview>(@autoclosure () -> Item, containerNamespace: Namespace.ID, preview: () -> Preview) -> some View](./draggable%28_,containernamespace,preview%29.md)
  Activates this view as the source of a drag and drop operation with a custom preview, preserving the identifier of the dragged item.
- [func draggable<Item>(Item.Type, containerNamespace: Namespace.ID?, () -> Item?) -> some View](./draggable%28_,containernamespace,_%29.md)
  Activates this view as the source of a drag and drop operation, allowing to provide optional identifiable payload and specify the namespace of the drag container this view belongs to.
- [func draggable<Item, ItemID>(Item.Type, id: KeyPath<Item, ItemID>, containerNamespace: Namespace.ID?, () -> Item?) -> some View](./draggable%28_,id,containernamespace,_%29.md)
  Activates this view as the source of a drag and drop operation, allowing to provide optional payload and specify the namespace of the drag container this view belongs to.
- [func draggable<Item, ItemID>(Item.Type, id: KeyPath<Item, ItemID>, item: @autoclosure () -> Item?, containerNamespace: Namespace.ID?) -> some View](./draggable%28_,id,item,containernamespace%29.md)
  Activates this view as the source of a drag and drop operation, allowing to provide optional payload and specify the namespace of the drag container this view belongs to.
- [func draggable<Item>(Item.Type, item: @autoclosure () -> Item?, containerNamespace: Namespace.ID?) -> some View](./draggable%28_,item,containernamespace%29.md)
  Activates this view as the source of a drag and drop operation, allowing to provide optional identifiable payload and specify the namespace of the drag container this view belongs to.
- [func draggable<ItemID>(containerItemID: ItemID, containerNamespace: Namespace.ID?) -> some View](./draggable%28containeritemid,containernamespace%29.md)
  Inside a drag container, activates this view as the source of a drag and drop operation. Supports lazy drag containers.
- [func dropConfiguration((DropSession) -> DropConfiguration) -> some View](./dropconfiguration%28_%29.md)
  Configures a drop session.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swiftui/view/ondropsessionupdated(_:))*
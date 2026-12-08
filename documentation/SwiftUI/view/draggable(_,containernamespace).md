# draggable(_:containerNamespace:)

**Framework**: SwiftUI  
**Kind**: method  
**Role**: Instance Method

Activates this view as the source of a drag and drop operation, preserving the identifier of the dragged item.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- visionOS 27.3+

## Declaration

```swift
nonisolated
func draggable<Item>(_ item: @autoclosure @escaping () -> Item, containerNamespace: Namespace.ID) -> some View where Item : Transferable, Item : Identifiable, Item.ID : Sendable
```

## Return Value

A view that activates this view as the source of a drag and drop operation, beginning with user gesture input.

## Discussion

Applying the `draggable(_:containerNamespace:)` modifier adds the appropriate gestures for drag and drop to this view. When a drag operation begins, a rendering of this view is generated and used as the preview image.

Because the item conforms to `Identifiable`, SwiftUI stores its identifier in the drag session. Drop destinations in the same app read it through [`draggedItemIDs(for:)`](../dropsession/localsession-swift.struct/draggeditemids%28for%29.md), and an enclosing [`dragContainer(for:in:_:)`](./dragcontainer%28for,in,_%29.md) uses it to identify this item.

```swift
@Namespace private var bookshelf

ForEach(books) { book in
    BookRow(book)
        .draggable(book, containerNamespace: bookshelf)
}
```

## Parameters

- `item`: The item to drag.
- `containerNamespace`: A namespace of the associated drag container. Use it to distinguish between multiple drag containers.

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
- [func dropDestination<T>(for: T.Type, isEnabled: Bool, action: ([T], DropSession) -> Void) -> some View](./dropdestination%28for,isenabled,action%29.md)
  Defines the destination of a drag and drop operation that provides a drop operation proposal and handles the dropped content with a closure that you specify.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swiftui/view/draggable(_:containernamespace:))*
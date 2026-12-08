# init(selection:selectionRange:selectionBehavior:matching:preferredItemEncoding:photoLibrary:label:)

**Framework**: PhotosUI  
**Kind**: init  
**Role**: Initializer

Creates a Photos picker that selects a collection of `PhotosPickerItem` from a given photo library, constrained to a range of selection counts.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- visionOS 27.3+

## Declaration

```swift
nonisolated
init<R>(selection: Binding<[PhotosPickerItem]>, selectionRange: R, selectionBehavior: PhotosPickerSelectionBehavior = .default, matching filter: PHPickerFilter? = nil, preferredItemEncoding: PhotosPickerItem.EncodingDisambiguationPolicy = .automatic, photoLibrary: PHPhotoLibrary, @ViewBuilder label: @Sendable () -> Label) where R : RangeExpression, R.Bound == Int
```

Available when `Label` conforms to `View`.

## Discussion

The user explicitly grants access only to items they choose, so photo library access authorization is not needed.

## Parameters

- `selection`: All items being shown and selected in the Photos picker.
- `selectionRange`: The number of items that can be selected. Leaving a range unbounded applies the default limits.
- `selectionBehavior`: The selection behavior of the Photos picker. Default is `.default`.
- `filter`: Types of items that can be shown. Default is `nil`. Setting it to `nil` means all supported types can be shown.
- `preferredItemEncoding`: The encoding disambiguation policy of selected items. Default is `.automatic`. Setting it to `.automatic` means the best encoding determined by the system will be used.
- `photoLibrary`: The photo library to choose from.
- `label`: The view that describes the action of choosing items from the photo library.


---

*[View on Apple Developer](https://developer.apple.com/documentation/photosui/photospicker/init(selection:selectionrange:selectionbehavior:matching:preferreditemencoding:photolibrary:label:))*
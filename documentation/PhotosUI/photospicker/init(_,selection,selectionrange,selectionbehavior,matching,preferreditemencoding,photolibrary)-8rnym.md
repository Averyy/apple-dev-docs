# init(_:selection:selectionRange:selectionBehavior:matching:preferredItemEncoding:photoLibrary:)

**Framework**: PhotosUI  
**Kind**: init  
**Role**: Initializer

Creates a Photos picker with its label generated from a localized string key that selects a collection of `PhotosPickerItem` from a given photo library, constrained to a range of selection counts.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- visionOS 27.3+

## Declaration

```swift
nonisolated
init<R>(_ titleKey: LocalizedStringKey, selection: Binding<[PhotosPickerItem]>, selectionRange: R, selectionBehavior: PhotosPickerSelectionBehavior = .default, matching filter: PHPickerFilter? = nil, preferredItemEncoding: PhotosPickerItem.EncodingDisambiguationPolicy = .automatic, photoLibrary: PHPhotoLibrary) where R : RangeExpression, R.Bound == Int
```

Available when `Label` is `Text`.

## Discussion

The user explicitly grants access only to items they choose, so photo library access authorization is not needed.

## Parameters

- `titleKey`: A localized string key that describes the purpose of showing the picker.
- `selection`: All items being shown and selected in the Photos picker.
- `selectionRange`: The number of items that can be selected. Leaving a range unbounded applies the default limits.
- `selectionBehavior`: The selection behavior of the Photos picker. Default is `.default`.
- `filter`: Types of items that can be shown. Default is `nil`. Setting it to `nil` means all supported types can be shown.
- `preferredItemEncoding`: The encoding disambiguation policy of selected items. Default is `.automatic`. Setting it to `.automatic` means the best encoding determined by the system will be used.
- `photoLibrary`: The photo library to choose from.


---

*[View on Apple Developer](https://developer.apple.com/documentation/photosui/photospicker/init(_:selection:selectionrange:selectionbehavior:matching:preferreditemencoding:photolibrary:)-8rnym)*
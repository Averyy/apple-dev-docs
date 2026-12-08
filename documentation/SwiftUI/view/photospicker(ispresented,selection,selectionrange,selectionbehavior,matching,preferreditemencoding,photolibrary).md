# photosPicker(isPresented:selection:selectionRange:selectionBehavior:matching:preferredItemEncoding:photoLibrary:)

**Framework**: SwiftUI  
**Kind**: method  
**Role**: Instance Method

Presents a Photos picker that selects a collection of `PhotosPickerItem` from a given photo library, constrained to a range of selection counts.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- visionOS 27.3+

## Declaration

```swift
nonisolated
func photosPicker<R>(isPresented: Binding<Bool>, selection: Binding<[PhotosPickerItem]>, selectionRange: R, selectionBehavior: PhotosPickerSelectionBehavior = .default, matching filter: PHPickerFilter? = nil, preferredItemEncoding: PhotosPickerItem.EncodingDisambiguationPolicy = .automatic, photoLibrary: PHPhotoLibrary) -> some View where R : RangeExpression, R.Bound == Int
```

## Discussion

The user explicitly grants access only to items they choose, so photo library access authorization is not needed.

## Parameters

- `isPresented`: The binding to whether the Photos picker should be shown.
- `selection`: All items being shown and selected in the Photos picker.
- `selectionRange`: The number of items that can be selected. Leaving a range unbounded applies the default limits.
- `selectionBehavior`: The selection behavior of the Photos picker. Default is `.default`.
- `filter`: Types of items that can be shown. Default is `nil`. Setting it to `nil` means all supported types can be shown.
- `preferredItemEncoding`: The encoding disambiguation policy of selected items. Default is `.automatic`. Setting it to `.automatic` means the best encoding determined by the system will be used.
- `photoLibrary`: The photo library to choose from.

## See Also

### PhotoKit
- [func photosPicker(isPresented: Binding<Bool>, selection: Binding<PhotosPickerItem?>, matching: PHPickerFilter?, preferredItemEncoding: PhotosPickerItem.EncodingDisambiguationPolicy) -> some View](./photospicker%28ispresented,selection,matching,preferreditemencoding%29.md)
  Presents a Photos picker that selects a `PhotosPickerItem`.
- [func photosPicker(isPresented: Binding<Bool>, selection: Binding<PhotosPickerItem?>, matching: PHPickerFilter?, preferredItemEncoding: PhotosPickerItem.EncodingDisambiguationPolicy, photoLibrary: PHPhotoLibrary) -> some View](./photospicker%28ispresented,selection,matching,preferreditemencoding,photolibrary%29.md)
  Presents a Photos picker that selects a `PhotosPickerItem` from a given photo library.
- [func photosPicker(isPresented: Binding<Bool>, selection: Binding<[PhotosPickerItem]>, maxSelectionCount: Int?, selectionBehavior: PhotosPickerSelectionBehavior, matching: PHPickerFilter?, preferredItemEncoding: PhotosPickerItem.EncodingDisambiguationPolicy) -> some View](./photospicker%28ispresented,selection,maxselectioncount,selectionbehavior,matching,preferreditemencoding%29.md)
  Presents a Photos picker that selects a collection of `PhotosPickerItem`.
- [func photosPicker(isPresented: Binding<Bool>, selection: Binding<[PhotosPickerItem]>, maxSelectionCount: Int?, selectionBehavior: PhotosPickerSelectionBehavior, matching: PHPickerFilter?, preferredItemEncoding: PhotosPickerItem.EncodingDisambiguationPolicy, photoLibrary: PHPhotoLibrary) -> some View](./photospicker%28ispresented,selection,maxselectioncount,selectionbehavior,matching,preferreditemencoding,photolibrary%29.md)
  Presents a Photos picker that selects a collection of `PhotosPickerItem` from a given photo library.
- [func photosPicker<R>(isPresented: Binding<Bool>, selection: Binding<[PhotosPickerItem]>, selectionRange: R, selectionBehavior: PhotosPickerSelectionBehavior, matching: PHPickerFilter?, preferredItemEncoding: PhotosPickerItem.EncodingDisambiguationPolicy) -> some View](./photospicker%28ispresented,selection,selectionrange,selectionbehavior,matching,preferreditemencoding%29.md)
  Presents a Photos picker that selects a collection of `PhotosPickerItem`, constrained to a range of selection counts.
- [func photosPickerAccessoryVisibility(Visibility, edges: Edge.Set) -> some View](./photospickeraccessoryvisibility%28_,edges%29.md)
  Sets the accessory visibility of the Photos picker. Accessories include anything between the content and the edge, like the navigation bar or the sidebar.
- [func photosPickerAutomaticDismissDisabled(Bool) -> some View](./photospickerautomaticdismissdisabled%28_%29.md)
  Conditionally prevents automatic dismissal of the Photos picker.
- [func photosPickerButtonType(primary: PHPickerPrimaryButtonType, secondary: PHPickerSecondaryButtonType) -> some View](./photospickerbuttontype%28primary,secondary%29.md)
  Sets the primary and secondary button types of the Photos picker.
- [func photosPickerContainerIdentifier(String?) -> some View](./photospickercontaineridentifier%28_%29.md)
  Limits the Photos picker to only show items in the specified container.
- [func photosPickerDisabledCapabilities(PHPickerCapabilities) -> some View](./photospickerdisabledcapabilities%28_%29.md)
  Disables capabilities of the Photos picker.
- [func photosPickerMetadataOptions(PHPickerMetadataOptions) -> some View](./photospickermetadataoptions%28_%29.md)
  Sets metadata options for the Photos picker.
- [func photosPickerOnPrimaryAction(() -> Void) -> some View](./photospickeronprimaryaction%28_%29.md)
  Sets the primary action handler for the Photos picker.
- [func photosPickerOnSecondaryAction(() -> Void) -> some View](./photospickeronsecondaryaction%28_%29.md)
  Sets the secondary action handler for the Photos picker.
- [func photosPickerPrompt(String?) -> some View](./photospickerprompt%28_%29.md)
  Sets the prompt of the Photos picker.
- [func photosPickerSearchText(_:)](./photospickersearchtext%28_%29.md)
  Sets search text of the Photos picker.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swiftui/view/photospicker(ispresented:selection:selectionrange:selectionbehavior:matching:preferreditemencoding:photolibrary:))*
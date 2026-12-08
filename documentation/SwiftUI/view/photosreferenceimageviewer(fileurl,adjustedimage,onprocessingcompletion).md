# photosReferenceImageViewer(fileURL:adjustedImage:onProcessingCompletion:)

**Framework**: SwiftUI  
**Kind**: method  
**Role**: Instance Method

Presents an image viewer for a given image file containing Apple Reference Image data when `fileURL` is set.

**Availability**:
- iOS 27.2+
- iPadOS 27.2+
- Mac Catalyst 27.2+
- macOS 27.2+

## Declaration

```swift
@MainActor
@preconcurrency func photosReferenceImageViewer(fileURL: Binding<URL?>, adjustedImage: CGImage?, onProcessingCompletion: ((Result<URL, any Error>) -> Void)?) -> some View
```

## Discussion

- Parameters

  - fileURL: A binding to an optional URL that refers to the file containing the Apple Reference Image. When non-nil, the sheet will be presented. Your app must have read access to this file.
  - adjustedImage: An adjusted rendition of the file’s image to display in place of it. Pass `nil` to show the file’s image itself. If the image can’t be read, the viewer shows the unadjusted file image instead, without reporting an error. Don’t modify the image’s underlying pixel data while it’s displayed. The reference image is still read from the file, not from this image.
  - onProcessingCompletion: An optional closure called when processing completes. The closure contains a file URL to a newly created file with processed reference image, or an error detailing why the processing failed. The new file is based on the input file, not the adjusted image. Your app should treat the returned file as the new representation of the provided reference image and future calls to the viewer should use this file.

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
- [func photosPicker<R>(isPresented: Binding<Bool>, selection: Binding<[PhotosPickerItem]>, selectionRange: R, selectionBehavior: PhotosPickerSelectionBehavior, matching: PHPickerFilter?, preferredItemEncoding: PhotosPickerItem.EncodingDisambiguationPolicy, photoLibrary: PHPhotoLibrary) -> some View](./photospicker%28ispresented,selection,selectionrange,selectionbehavior,matching,preferreditemencoding,photolibrary%29.md)
  Presents a Photos picker that selects a collection of `PhotosPickerItem` from a given photo library, constrained to a range of selection counts.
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


---

*[View on Apple Developer](https://developer.apple.com/documentation/swiftui/view/photosreferenceimageviewer(fileurl:adjustedimage:onprocessingcompletion:))*
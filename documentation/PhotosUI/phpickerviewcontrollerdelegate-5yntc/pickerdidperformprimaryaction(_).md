# pickerDidPerformPrimaryAction(_:)

**Framework**: PhotosUI  
**Kind**: method  
**Role**: Instance Method  
**Required**: Yes

Called when the user taps the primary button.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- visionOS 27.3+

## Declaration

```swift
@MainActor
@preconcurrency func pickerDidPerformPrimaryAction(_ picker: PHPickerViewController)
```

## Discussion

The picker won’t be automatically dismissed when this method is called.

## Default Implementations

### PHPickerViewControllerDelegate Implementations
- [func pickerDidPerformPrimaryAction(PHPickerViewController)](./pickerdidperformprimaryaction%28_%29-2knz4.md)
  Called when the user taps the primary button.


---

*[View on Apple Developer](https://developer.apple.com/documentation/photosui/phpickerviewcontrollerdelegate-5yntc/pickerdidperformprimaryaction(_:))*
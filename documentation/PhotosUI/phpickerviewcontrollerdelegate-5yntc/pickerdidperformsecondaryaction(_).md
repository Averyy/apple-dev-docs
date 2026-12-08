# pickerDidPerformSecondaryAction(_:)

**Framework**: PhotosUI  
**Kind**: method  
**Role**: Instance Method  
**Required**: Yes

Called when the user taps the secondary button.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- visionOS 27.3+

## Declaration

```swift
@MainActor
@preconcurrency func pickerDidPerformSecondaryAction(_ picker: PHPickerViewController)
```

## Discussion

The picker won’t be automatically dismissed when this method is called.

## Default Implementations

### PHPickerViewControllerDelegate Implementations
- [func pickerDidPerformSecondaryAction(PHPickerViewController)](./pickerdidperformsecondaryaction%28_%29-8zcsa.md)
  Called when the user taps the secondary button.


---

*[View on Apple Developer](https://developer.apple.com/documentation/photosui/phpickerviewcontrollerdelegate-5yntc/pickerdidperformsecondaryaction(_:))*
# fractionCompleted

**Framework**: Foundation  
**Kind**: property  
**Role**: Instance Property

The proportion of work completed. This takes into account the fraction completed in its children instances if children are present. If `self` is indeterminate, the value will be 0.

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
final var fractionCompleted: Double { get }
```

## See Also

### Inspecting progress
- [var totalCount: Int?](./totalcount.md)
  The total units of work.
- [var completedCount: Int](./completedcount.md)
  The completed units of work. If `self` is indeterminate, the value will be 0.
- [var isIndeterminate: Bool](./isindeterminate.md)
  The state of initialization of `totalCount`. If `totalCount` is `nil`, the value will be `true`.
- [var isFinished: Bool](./isfinished.md)
  The state of completion of work. If `completedCount` >= `totalCount`, the value will be `true`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/progressreporter/fractioncompleted)*
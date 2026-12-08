# subprogress(assigningCount:)

**Framework**: Foundation  
**Kind**: method  
**Role**: Instance Method

Returns a `Subprogress` representing a portion of `self` which can be passed to any method that reports progress.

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
final func subprogress(assigningCount portionOfParentTotal: Int) -> Subprogress
```

## Return Value

A `Subprogress` instance.

## Discussion

If the `Subprogress` is not converted into a `ProgressManager` (for example, due to an error or early return), then the assigned count is marked as completed in the parent `ProgressManager`.

## Parameters

- `portionOfParentTotal`: The portion of `totalCount` to be delegated to the `Subprogress`.

## See Also

### Working with other progress reporters
- [struct Subprogress](../subprogress.md)
  Subprogress is used to establish parent-child relationship between two instances of `ProgressManager`.
- [func assign(count: Int, to: Progress)](./assign%28count,to%29-87zdf.md)
  Adds a Foundation’s `Progress` instance as a child which constitutes a certain `count` of `self`’s `totalCount`.
- [func assign(count: Int, to: ProgressReporter)](./assign%28count,to%29-98a77.md)
  Adds a `ProgressReporter` as a child, with its progress representing a portion of `self`’s progress.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/progressmanager/subprogress(assigningcount:))*
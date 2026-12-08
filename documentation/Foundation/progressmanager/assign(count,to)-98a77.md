# assign(count:to:)

**Framework**: Foundation  
**Kind**: method  
**Role**: Instance Method

Adds a `ProgressReporter` as a child, with its progress representing a portion of `self`’s progress.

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
final func assign(count: Int, to reporter: ProgressReporter)
```

## Discussion

If a cycle is detected, this will cause a crash at runtime.

## Parameters

- `count`: Units, which is a portion of `totalCount`delegated to an instance of `Subprogress`.
- `reporter`: A `ProgressReporter` instance.

## See Also

### Working with other progress reporters
- [func subprogress(assigningCount: Int) -> Subprogress](./subprogress%28assigningcount%29.md)
  Returns a `Subprogress` representing a portion of `self` which can be passed to any method that reports progress.
- [struct Subprogress](../subprogress.md)
  Subprogress is used to establish parent-child relationship between two instances of `ProgressManager`.
- [func assign(count: Int, to: Progress)](./assign%28count,to%29-87zdf.md)
  Adds a Foundation’s `Progress` instance as a child which constitutes a certain `count` of `self`’s `totalCount`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/progressmanager/assign(count:to:)-98a77)*
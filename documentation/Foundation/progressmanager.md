# ProgressManager

**Framework**: Foundation  
**Kind**: class  
**Role**: Class

An object that conveys ongoing progress to the user for a specified task.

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
@dynamicMemberLookup
final class ProgressManager
```

## Topics

### Creating a progress manager
- [convenience init(totalCount: Int?)](./progressmanager/init%28totalcount%29.md)
  Initializes `self` with `totalCount`.
### Inspecting progress
- [var totalCount: Int?](./progressmanager/totalcount.md)
  The total units of work.
- [var completedCount: Int](./progressmanager/completedcount.md)
  The completed units of work.
- [var fractionCompleted: Double](./progressmanager/fractioncompleted.md)
  The proportion of work completed. This takes into account the fraction completed in its children instances if children are present. If `self` is indeterminate, the value will be 0.0.
- [var isIndeterminate: Bool](./progressmanager/isindeterminate.md)
  The state of initialization of `totalCount`. If `totalCount` is `nil`, the value will be `true`.
- [var isFinished: Bool](./progressmanager/isfinished.md)
  The state of completion of work. If `completedCount` >= `totalCount`, the value will be `true`.
### Reporting progress
- [var reporter: ProgressReporter](./progressmanager/reporter.md)
  A `ProgressReporter` instance, used for providing read-only observation of progress updates or composing into other `ProgressManager`s.
### Adjusting progress
- [func complete(count: Int)](./progressmanager/complete%28count%29.md)
  Increases `completedCount` by `count`.
- [func setCounts((inout Int, inout Int?) -> Void)](./progressmanager/setcounts%28_%29.md)
### Working with progress properties
- [subscript<P>(dynamicMember _: KeyPath<ProgressManager.Properties, P.Type>) -> Int](./progressmanager/subscript%28dynamicmember%29-1qb7p.md)
  Gets or sets custom integer properties.
- [subscript<P>(dynamicMember _: KeyPath<ProgressManager.Properties, P.Type>) -> P.Value](./progressmanager/subscript%28dynamicmember%29-62at9.md)
  Gets or sets custom double properties.
- [subscript<P>(dynamicMember _: KeyPath<ProgressManager.Properties, P.Type>) -> Duration](./progressmanager/subscript%28dynamicmember%29-5rw99.md)
  Gets or sets custom duration properties.
- [subscript<P>(dynamicMember _: KeyPath<ProgressManager.Properties, P.Type>) -> UInt64](./progressmanager/subscript%28dynamicmember%29-7h16n.md)
  Gets or sets custom unsigned integer properties.
- [subscript<P>(dynamicMember _: KeyPath<ProgressManager.Properties, P.Type>) -> UInt64](./progressmanager/subscript%28dynamicmember%29-8tb3b.md)
  Gets or sets custom unsigned integer properties.
- [subscript<P>(dynamicMember _: KeyPath<ProgressManager.Properties, P.Type>) -> String?](./progressmanager/subscript%28dynamicmember%29-5rh0j.md)
  Gets or sets custom string properties.
- [subscript<P>(dynamicMember _: KeyPath<ProgressManager.Properties, P.Type>) -> URL?](./progressmanager/subscript%28dynamicmember%29-7r4v2.md)
  Gets or sets custom URL properties.
- [ProgressManager.Property](./progressmanager/property.md)
  A type that conveys additional task-specific information on progress.
- [ProgressManager.Properties](./progressmanager/properties.md)
### Working with other progress reporters
- [func subprogress(assigningCount: Int) -> Subprogress](./progressmanager/subprogress%28assigningcount%29.md)
  Returns a `Subprogress` representing a portion of `self` which can be passed to any method that reports progress.
- [struct Subprogress](./subprogress.md)
  Subprogress is used to establish parent-child relationship between two instances of `ProgressManager`.
- [func assign(count: Int, to: Progress)](./progressmanager/assign%28count,to%29-87zdf.md)
  Adds a Foundation’s `Progress` instance as a child which constitutes a certain `count` of `self`’s `totalCount`.
- [func assign(count: Int, to: ProgressReporter)](./progressmanager/assign%28count,to%29-98a77.md)
  Adds a `ProgressReporter` as a child, with its progress representing a portion of `self`’s progress.
### Summarizing progress
- [func summary<P>(of: KeyPath<ProgressManager.Properties, P.Type>) -> P.Summary](./progressmanager/summary%28of%29-3r60q.md)
  Returns a summary for a custom integer property across the progress subtree.
- [func summary<P>(of: KeyPath<ProgressManager.Properties, P.Type>) -> P.Summary](./progressmanager/summary%28of%29-3voby.md)
  Returns a summary for a custom double property across the progress subtree.
- [func summary<P>(of: KeyPath<ProgressManager.Properties, P.Type>) -> P.Summary](./progressmanager/summary%28of%29-73lzs.md)
  Returns a summary for a custom duration property across the progress subtree.
- [func summary<P>(of: KeyPath<ProgressManager.Properties, P.Type>) -> P.Summary](./progressmanager/summary%28of%29-txm5.md)
  Returns a summary for a custom unsigned integer property across the progress subtree.
- [func summary<P>(of: KeyPath<ProgressManager.Properties, P.Type>) -> P.Summary](./progressmanager/summary%28of%29-7jb53.md)
  Returns a summary for a custom unsigned integer property across the progress subtree.
- [func summary<P>(of: KeyPath<ProgressManager.Properties, P.Type>) -> P.Summary](./progressmanager/summary%28of%29-bfr7.md)
  Returns a summary for a custom string property across the progress subtree.
- [func summary<P>(of: KeyPath<ProgressManager.Properties, P.Type>) -> P.Summary](./progressmanager/summary%28of%29-3kyy8.md)
  Returns a summary for a custom URL property across the progress subtree.
### Default Implementations
- [CustomDebugStringConvertible Implementations](./progressmanager/customdebugstringconvertible-implementations.md)
- [CustomStringConvertible Implementations](./progressmanager/customstringconvertible-implementations.md)
- [Equatable Implementations](./progressmanager/equatable-implementations.md)

## Relationships

### Conforms To
- [Copyable](../Swift/copyable.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Escapable](../Swift/escapable.md)
- [Hashable](../Swift/hashable.md)
- [Observable](../Observation/observable.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Progress
- [struct Subprogress](./subprogress.md)
  Subprogress is used to establish parent-child relationship between two instances of `ProgressManager`.
- [class ProgressReporter](./progressreporter.md)
  ProgressReporter is a wrapper for ProgressManager that carries information about ProgressManager.
- [protocol ProgressReporting](./progressreporting.md)
  An interface for objects that report progress using a single progress instance.
- [class Progress](./progress.md)
  An object that conveys ongoing progress to the user for a specified task.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/progressmanager)*
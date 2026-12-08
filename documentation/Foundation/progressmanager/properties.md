# ProgressManager.Properties

**Framework**: Foundation  
**Kind**: enum  
**Role**: Enumeration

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
@frozen
enum Properties
```

## Topics

### Instance Properties
- [var completedByteCount: ProgressManager.Properties.CompletedByteCount.Type](./properties/completedbytecount-swift.property.md)
  The number of completed bytes.
- [var completedFileCount: ProgressManager.Properties.CompletedFileCount.Type](./properties/completedfilecount-swift.property.md)
  The number of completed files.
- [var estimatedTimeRemaining: ProgressManager.Properties.EstimatedTimeRemaining.Type](./properties/estimatedtimeremaining-swift.property.md)
  The amount of time remaining in the processing of files.
- [var throughput: ProgressManager.Properties.Throughput.Type](./properties/throughput-swift.property.md)
  The throughput, in bytes per second.
- [var totalByteCount: ProgressManager.Properties.TotalByteCount.Type](./properties/totalbytecount-swift.property.md)
  The total number of bytes.
- [var totalFileCount: ProgressManager.Properties.TotalFileCount.Type](./properties/totalfilecount-swift.property.md)
  The total number of files.
### Enumerations
- [ProgressManager.Properties.CompletedByteCount](./properties/completedbytecount-swift.enum.md)
- [ProgressManager.Properties.CompletedFileCount](./properties/completedfilecount-swift.enum.md)
- [ProgressManager.Properties.EstimatedTimeRemaining](./properties/estimatedtimeremaining-swift.enum.md)
- [ProgressManager.Properties.Throughput](./properties/throughput-swift.enum.md)
- [ProgressManager.Properties.TotalByteCount](./properties/totalbytecount-swift.enum.md)
- [ProgressManager.Properties.TotalFileCount](./properties/totalfilecount-swift.enum.md)

## Relationships

### Conforms To
- [BitwiseCopyable](../../Swift/bitwisecopyable.md)
- [Copyable](../../Swift/copyable.md)
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)

## See Also

### Working with progress properties
- [subscript<P>(dynamicMember _: KeyPath<ProgressManager.Properties, P.Type>) -> Int](./subscript%28dynamicmember%29-1qb7p.md)
  Gets or sets custom integer properties.
- [subscript<P>(dynamicMember _: KeyPath<ProgressManager.Properties, P.Type>) -> P.Value](./subscript%28dynamicmember%29-62at9.md)
  Gets or sets custom double properties.
- [subscript<P>(dynamicMember _: KeyPath<ProgressManager.Properties, P.Type>) -> Duration](./subscript%28dynamicmember%29-5rw99.md)
  Gets or sets custom duration properties.
- [subscript<P>(dynamicMember _: KeyPath<ProgressManager.Properties, P.Type>) -> UInt64](./subscript%28dynamicmember%29-7h16n.md)
  Gets or sets custom unsigned integer properties.
- [subscript<P>(dynamicMember _: KeyPath<ProgressManager.Properties, P.Type>) -> UInt64](./subscript%28dynamicmember%29-8tb3b.md)
  Gets or sets custom unsigned integer properties.
- [subscript<P>(dynamicMember _: KeyPath<ProgressManager.Properties, P.Type>) -> String?](./subscript%28dynamicmember%29-5rh0j.md)
  Gets or sets custom string properties.
- [subscript<P>(dynamicMember _: KeyPath<ProgressManager.Properties, P.Type>) -> URL?](./subscript%28dynamicmember%29-7r4v2.md)
  Gets or sets custom URL properties.
- [ProgressManager.Property](./property.md)
  A type that conveys additional task-specific information on progress.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/progressmanager/properties)*
# subscript(dynamicMember:)

**Framework**: Foundation  
**Kind**: subscript  
**Role**: Instance Subscript

Gets or sets custom URL properties.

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
final subscript<P>(dynamicMember key: KeyPath<ProgressManager.Properties, P.Type>) -> URL? where P : ProgressManager.Property, P.Summary == [URL?], P.Value == URL? { get set }
```

## Overview

This subscript provides read-write access to custom progress properties where the value type is `URL?` and the summary type is `[URL?]`. If the property has not been set, the getter returns the property’s default value.

## Parameters

- `key`: A key path to the custom URL property type.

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
- [ProgressManager.Property](./property.md)
  A type that conveys additional task-specific information on progress.
- [ProgressManager.Properties](./properties.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/progressmanager/subscript(dynamicmember:)-7r4v2)*
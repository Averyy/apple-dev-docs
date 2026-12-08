# summary(of:)

**Framework**: Foundation  
**Kind**: method  
**Role**: Instance Method

Returns a summary for the specified URL property across the progress subtree.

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
final func summary<P>(of property: KeyPath<ProgressManager.Properties, P.Type>) -> [URL?] where P : ProgressManager.Property, P.Summary == [URL?], P.Value == URL?
```

## Return Value

The aggregated summary value for the specified property across the entire subtree.

## Discussion

This method aggregates the values of a custom URL property from the underlying progress manager and all its children, returning a consolidated summary value.

## Parameters

- `property`: The type of the URL property to summarize. Must be a property where both the value and summary types are `URL?` and `[URL?]` respectively.

## See Also

### Summarizing progress
- [func summary<P>(of: KeyPath<ProgressManager.Properties, P.Type>) -> Int](./summary%28of%29-7u7bg.md)
  Returns a summary for the specified integer property across the progress subtree.
- [func summary<P>(of: KeyPath<ProgressManager.Properties, P.Type>) -> Double](./summary%28of%29-4lsh2.md)
  Returns a summary for the specified double property across the progress subtree.
- [func summary<P>(of: KeyPath<ProgressManager.Properties, P.Type>) -> Duration](./summary%28of%29-vlsj.md)
  Returns a summary for the specified duration property across the progress subtree.
- [func summary<P>(of: KeyPath<ProgressManager.Properties, P.Type>) -> UInt64](./summary%28of%29-7xg8c.md)
  Returns a summary for the specified unsigned integer property across the progress subtree.
- [func summary<P>(of: KeyPath<ProgressManager.Properties, P.Type>) -> [UInt64]](./summary%28of%29-2qbq7.md)
  Returns a summary for the specified unsigned integer array property across the progress subtree.
- [func summary<P>(of: KeyPath<ProgressManager.Properties, P.Type>) -> [String?]](./summary%28of%29-5klzp.md)
  Returns a summary for the specified string property across the progress subtree.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/progressreporter/summary(of:)-6x2a5)*
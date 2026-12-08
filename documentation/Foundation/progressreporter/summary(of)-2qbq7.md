# summary(of:)

**Framework**: Foundation  
**Kind**: method  
**Role**: Instance Method

Returns a summary for the specified unsigned integer array property across the progress subtree.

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
final func summary<P>(of property: KeyPath<ProgressManager.Properties, P.Type>) -> [UInt64] where P : ProgressManager.Property, P.Summary == [UInt64], P.Value == UInt64
```

## Return Value

The aggregated summary value for the specified property across the entire subtree.

## Discussion

This method aggregates the values of a custom unsigned integer property from the underlying progress manager and all its children, returning a consolidated summary value as an array.

## Parameters

- `property`: The type of the unsigned integer property to summarize. Must be a property where the value type is `UInt64` and the summary type is `[UInt64]`.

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
- [func summary<P>(of: KeyPath<ProgressManager.Properties, P.Type>) -> [String?]](./summary%28of%29-5klzp.md)
  Returns a summary for the specified string property across the progress subtree.
- [func summary<P>(of: KeyPath<ProgressManager.Properties, P.Type>) -> [URL?]](./summary%28of%29-6x2a5.md)
  Returns a summary for the specified URL property across the progress subtree.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/progressreporter/summary(of:)-2qbq7)*
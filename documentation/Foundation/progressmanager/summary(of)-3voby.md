# summary(of:)

**Framework**: Foundation  
**Kind**: method  
**Role**: Instance Method

Returns a summary for a custom double property across the progress subtree.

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
final func summary<P>(of property: KeyPath<ProgressManager.Properties, P.Type>) -> P.Summary where P : ProgressManager.Property, P.Summary == Double, P.Value == Double
```

## Return Value

A `Double` summary value for the specified property.

## Discussion

This method aggregates the values of a custom double property from this progress manager and all its children, returning a consolidated summary value.

## Parameters

- `property`: The type of the double property to summarize. Must be a property where both the value and summary types are `Double`.

## See Also

### Summarizing progress
- [func summary<P>(of: KeyPath<ProgressManager.Properties, P.Type>) -> P.Summary](./summary%28of%29-3r60q.md)
  Returns a summary for a custom integer property across the progress subtree.
- [func summary<P>(of: KeyPath<ProgressManager.Properties, P.Type>) -> P.Summary](./summary%28of%29-73lzs.md)
  Returns a summary for a custom duration property across the progress subtree.
- [func summary<P>(of: KeyPath<ProgressManager.Properties, P.Type>) -> P.Summary](./summary%28of%29-txm5.md)
  Returns a summary for a custom unsigned integer property across the progress subtree.
- [func summary<P>(of: KeyPath<ProgressManager.Properties, P.Type>) -> P.Summary](./summary%28of%29-7jb53.md)
  Returns a summary for a custom unsigned integer property across the progress subtree.
- [func summary<P>(of: KeyPath<ProgressManager.Properties, P.Type>) -> P.Summary](./summary%28of%29-bfr7.md)
  Returns a summary for a custom string property across the progress subtree.
- [func summary<P>(of: KeyPath<ProgressManager.Properties, P.Type>) -> P.Summary](./summary%28of%29-3kyy8.md)
  Returns a summary for a custom URL property across the progress subtree.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/progressmanager/summary(of:)-3voby)*
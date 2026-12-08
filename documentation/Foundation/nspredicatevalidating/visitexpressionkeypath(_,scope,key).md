# visitExpressionKeyPath(_:scope:key:)

**Framework**: Foundation  
**Kind**: method  
**Role**: Instance Method

**Availability**:
- iOS 26.4+
- iPadOS 26.4+
- Mac Catalyst 26.4+
- macOS 26.4+
- tvOS 26.4+
- visionOS 26.4+
- watchOS 26.4+

## Declaration

```swift
optional func visitExpressionKeyPath(_ expression: NSExpression, scope: String?, key: String?) throws
```

```objc
- (BOOL) visitExpressionKeyPath:(NSExpression *) expression scope:(NSString *) scope key:(NSString *) key error:(NSError **) error;
```

## See Also

### Performing predicate validation
- [func visit(NSPredicate) throws](./visit%28_%29-491gq.md)
- [func visit(NSExpression) throws](./visit%28_%29-9s9ho.md)
- [func visit(NSComparisonPredicate.Operator) throws](./visit%28_%29-9r82q.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/nspredicatevalidating/visitexpressionkeypath(_:scope:key:))*
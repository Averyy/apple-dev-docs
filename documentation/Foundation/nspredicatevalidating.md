# NSPredicateValidating

**Framework**: Foundation  
**Kind**: protocol  
**Role**: Protocol

A protocol that defines methods for validating predicates.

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
protocol NSPredicateValidating : NSObjectProtocol
```

```objc
@protocol NSPredicateValidating <NSObject>
```

## Topics

### Performing predicate validation
- [func visit(NSPredicate) throws](./nspredicatevalidating/visit%28_%29-491gq.md)
- [func visit(NSExpression) throws](./nspredicatevalidating/visit%28_%29-9s9ho.md)
- [func visit(NSComparisonPredicate.Operator) throws](./nspredicatevalidating/visit%28_%29-9r82q.md)
- [func visitExpressionKeyPath(NSExpression, scope: String?, key: String?) throws](./nspredicatevalidating/visitexpressionkeypath%28_,scope,key%29.md)

## Relationships

### Inherits From
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)

## See Also

### Validating a predicate
- [func allowEvaluation(validator: any NSPredicateValidating) throws](./nspredicate/allowevaluation%28validator%29.md)
- [func allowEvaluation()](./nspredicate/allowevaluation%28%29.md)
  Forces a securely decoded predicate to allow evaluation.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/nspredicatevalidating)*
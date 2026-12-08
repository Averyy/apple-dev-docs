# allowEvaluation(validator:)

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
func allowEvaluation(validator: any NSPredicateValidating) throws
```

```objc
- (BOOL) allowEvaluationWithValidator:(id<NSPredicateValidating>) validator error:(NSError **) error;
```

## See Also

### Validating a predicate
- [protocol NSPredicateValidating](../nspredicatevalidating.md)
  A protocol that defines methods for validating predicates.
- [func allowEvaluation()](./allowevaluation%28%29.md)
  Forces a securely decoded predicate to allow evaluation.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/nspredicate/allowevaluation(validator:))*
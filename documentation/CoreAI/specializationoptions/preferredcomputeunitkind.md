# preferredComputeUnitKind

**Framework**: Core AI  
**Kind**: property  
**Role**: Instance Property

The preferred compute unit kind, if one was specified.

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
var preferredComputeUnitKind: ComputeUnitKind? { get }
```

## Discussion

When set, the specialization process maximizes use of this compute unit kind. Fallback to other kinds in [`allowedComputeUnitKinds`](./allowedcomputeunitkinds.md) may still occur for operations or operation patterns that are incompatible with the preferred kind. Operation patterns refer to groups of operations that are fused or transformed together during specialization; an operation that is individually compatible with the preferred unit kind may be part of a fused pattern that is not.

## See Also

### Configuring compute units
- [var allowedComputeUnitKinds: Set<ComputeUnitKind>](./allowedcomputeunitkinds.md)
  The set of compute units the specialized model can use.


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/specializationoptions/preferredcomputeunitkind)*
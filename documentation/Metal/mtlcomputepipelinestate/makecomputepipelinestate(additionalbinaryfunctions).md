# makeComputePipelineState(additionalBinaryFunctions:)

**Framework**: Metal  
**Kind**: method  
**Role**: Instance Method  
**Required**: Yes

Allocates a new compute pipeline state by adding binary functions to this pipeline state.

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+
- macOS 26.0+
- tvOS 26.0+
- visionOS 26.0+

## Declaration

```swift
func makeComputePipelineState(additionalBinaryFunctions: [any MTL4BinaryFunction]) throws -> any MTLComputePipelineState
```

```objc
- (id<MTLComputePipelineState>) newComputePipelineStateWithBinaryFunctions:(NSArray<id<MTL4BinaryFunction>> *) additionalBinaryFunctions error:(NSError **) error;
```

## Return Value

A new compute pipeline state upon success, otherwise `nil`.

## Parameters

- `additionalBinaryFunctions`: A non-`nil` array containing binary functions to add to this pipeline.

## See Also

### Adding visible functions
- [func makeComputePipelineStateWithAdditionalBinaryFunctions(functions: [any MTLFunction]) throws -> any MTLComputePipelineState](./makecomputepipelinestatewithadditionalbinaryfunctions%28functions%29.md)
  Creates a new pipeline state object with additional callable functions.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlcomputepipelinestate/makecomputepipelinestate(additionalbinaryfunctions:))*
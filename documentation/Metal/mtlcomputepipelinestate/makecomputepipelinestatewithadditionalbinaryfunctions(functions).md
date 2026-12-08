# makeComputePipelineStateWithAdditionalBinaryFunctions(functions:)

**Framework**: Metal  
**Kind**: method  
**Role**: Instance Method  
**Required**: Yes

Creates a new pipeline state object with additional callable functions.

**Availability**:
- iOS 14.0+
- iPadOS 14.0+
- Mac Catalyst 14.0+
- macOS 11.0+
- tvOS 16.0+
- visionOS 1.0+

## Declaration

```swift
func makeComputePipelineStateWithAdditionalBinaryFunctions(functions: [any MTLFunction]) throws -> any MTLComputePipelineState
```

```objc
- (id<MTLComputePipelineState>) newComputePipelineStateWithAdditionalBinaryFunctions:(NSArray<id<MTLFunction>> *) functions error:(NSError **) error;
```

## Return Value

A new compute pipeline state with access to the provided functions. When this value is `nil`, an error occurred during handle creation.

## Parameters

- `functions`: The list of additional functions that you want to be able to call.

## See Also

### Adding visible functions
- [func makeComputePipelineState(additionalBinaryFunctions: [any MTL4BinaryFunction]) throws -> any MTLComputePipelineState](./makecomputepipelinestate%28additionalbinaryfunctions%29.md)
  Allocates a new compute pipeline state by adding binary functions to this pipeline state.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlcomputepipelinestate/makecomputepipelinestatewithadditionalbinaryfunctions(functions:))*
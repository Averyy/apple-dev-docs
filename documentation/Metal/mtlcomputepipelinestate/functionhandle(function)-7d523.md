# functionHandle(function:)

**Framework**: Metal  
**Kind**: method  
**Role**: Instance Method  
**Required**: Yes

Creates a function handle for a visible function.

**Availability**:
- iOS 14.0+
- iPadOS 14.0+
- Mac Catalyst 14.0+
- macOS 11.0+
- tvOS 16.0+
- visionOS 1.0+

## Declaration

```swift
func functionHandle(function: any MTLFunction) -> (any MTLFunctionHandle)?
```

```objc
- (id<MTLFunctionHandle>) functionHandleWithFunction:(id<MTLFunction>) function;
```

## Return Value

A handle to the visible function. When this value is `nil`, an error occurred during handle creation.

## Parameters

- `function`: An [`MTLFunction`](../mtlfunction.md) instance that represents the visible function to create a handle for.

## See Also

### Creating function handles
- [func functionHandle(function: any MTL4BinaryFunction) -> (any MTLFunctionHandle)?](./functionhandle%28function%29-8spaa.md)
  Gets the function handle for a function this pipeline links at the binary level.
- [func functionHandle(withName: String) -> (any MTLFunctionHandle)?](./functionhandle%28withname%29.md)
  Gets the function handle for a function this pipeline links at the Metal IR level by name.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlcomputepipelinestate/functionhandle(function:)-7d523)*
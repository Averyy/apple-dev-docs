# functionHandle(function:)

**Framework**: Metal  
**Kind**: method  
**Role**: Instance Method  
**Required**: Yes

Gets the function handle for a function this pipeline links at the binary level.

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+
- macOS 26.0+
- tvOS 26.0+
- visionOS 26.0+

## Declaration

```swift
func functionHandle(function: any MTL4BinaryFunction) -> (any MTLFunctionHandle)?
```

```objc
- (id<MTLFunctionHandle>) functionHandleWithBinaryFunction:(id<MTL4BinaryFunction>) function;
```

## Return Value

A function handle corresponding to the function if the binary function matches a function in this pipeline state, otherwise `nil`.

## Parameters

- `function`: A binary function object representing the function binary to find.

## See Also

### Creating function handles
- [func functionHandle(function: any MTLFunction) -> (any MTLFunctionHandle)?](./functionhandle%28function%29-7d523.md)
  Creates a function handle for a visible function.
- [func functionHandle(withName: String) -> (any MTLFunctionHandle)?](./functionhandle%28withname%29.md)
  Gets the function handle for a function this pipeline links at the Metal IR level by name.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlcomputepipelinestate/functionhandle(function:)-8spaa)*
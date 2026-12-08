# functionHandle(withName:)

**Framework**: Metal  
**Kind**: method  
**Role**: Instance Method  
**Required**: Yes

Gets the function handle for a function this pipeline links at the Metal IR level by name.

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+
- macOS 26.0+
- tvOS 26.0+
- visionOS 26.0+

## Declaration

```swift
func functionHandle(withName name: String) -> (any MTLFunctionHandle)?
```

```objc
- (id<MTLFunctionHandle>) functionHandleWithName:(NSString *) name;
```

## Return Value

A function handle corresponding to the function if the name matches a function in this pipeline state, otherwise `nil`.

## Parameters

- `name`: A string representing the name of the function.

## See Also

### Creating function handles
- [func functionHandle(function: any MTLFunction) -> (any MTLFunctionHandle)?](./functionhandle%28function%29-7d523.md)
  Creates a function handle for a visible function.
- [func functionHandle(function: any MTL4BinaryFunction) -> (any MTLFunctionHandle)?](./functionhandle%28function%29-8spaa.md)
  Gets the function handle for a function this pipeline links at the binary level.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlcomputepipelinestate/functionhandle(withname:))*
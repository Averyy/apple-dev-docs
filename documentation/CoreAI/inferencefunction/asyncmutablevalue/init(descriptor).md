# init(descriptor:)

**Framework**: Core AI  
**Kind**: init  
**Role**: Initializer

Initialize a new state by creating a value matching the provided descriptor.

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
init(descriptor: consuming InferenceValue.Descriptor)
```

## Discussion

Note that the descriptor must not have a dynamic shape.

## Parameters

- `descriptor`: The descriptor of the inference value to be constructed and held by this state.

## See Also

### Creating an async mutable value
- [init(consuming CVMutablePixelBuffer)](./init%28_%29-4aqgq.md)
  Initialize the state from an existing pixel buffer.
- [init(consuming NDArray)](./init%28_%29-x6se.md)
  Initialize the state from an existing ndArray.
- [init(unsafeBuffer: consuming any MTLBuffer, byteOffset: Int, scalarType: NDArray.ScalarType, shape: [Int], strides: [Int], interleaveLayout: NDArray.InterleaveLayout?)](./init%28unsafebuffer,byteoffset,scalartype,shape,strides,interleavelayout%29.md)
  Creates an async ndArray value that directly references the provided metal buffer, interpreted as the specified scalar type and shape.


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/inferencefunction/asyncmutablevalue/init(descriptor:))*
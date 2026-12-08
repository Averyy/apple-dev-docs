# objectPayloadAlignment

**Framework**: Metal  
**Kind**: property  
**Role**: Instance Property  
**Required**: Yes

The alignment, in bytes, of the payload type.

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.0+
- macOS 13.0+
- tvOS 16.0+
- visionOS 1.0+

## Declaration

```swift
var objectPayloadAlignment: Int { get }
```

```objc
@property (readonly) NSUInteger objectPayloadAlignment;
```

## See Also

### Inspecting the payload layout
- [var objectPayloadDataSize: Int](./objectpayloaddatasize.md)
  The size, in bytes, of the payload type as the shader declares it.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlobjectpayloadbinding/objectpayloadalignment)*
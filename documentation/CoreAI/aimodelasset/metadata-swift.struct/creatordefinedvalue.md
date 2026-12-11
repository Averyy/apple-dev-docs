# AIModelAsset.Metadata.CreatorDefinedValue

**Framework**: Core AI  
**Kind**: enum  
**Role**: Enumeration

A custom metadata value.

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
enum CreatorDefinedValue
```

## Topics

### Defining value types
- [AIModelAsset.Metadata.CreatorDefinedValue.string(_:)](./creatordefinedvalue/string%28_%29.md)
  A string value.
- [AIModelAsset.Metadata.CreatorDefinedValue.integer(_:)](./creatordefinedvalue/integer%28_%29.md)
  An integer value.
- [AIModelAsset.Metadata.CreatorDefinedValue.number(_:)](./creatordefinedvalue/number%28_%29.md)
  A double-precision floating-point value.
- [AIModelAsset.Metadata.CreatorDefinedValue.bool(_:)](./creatordefinedvalue/bool%28_%29.md)
  A Boolean value.
- [case array([AIModelAsset.Metadata.CreatorDefinedValue])](./creatordefinedvalue/array%28_%29.md)
  An array of creator-defined values.
- [case dictionary([String : AIModelAsset.Metadata.CreatorDefinedValue])](./creatordefinedvalue/dictionary%28_%29.md)
  A dictionary of creator-defined values.
### Initializers
- [init([String : AIModelAsset.Metadata.CreatorDefinedValue])](./creatordefinedvalue/init%28_%29-1q79a.md)
  Creates a value containing the specified dictionary.
- [init(Bool)](./creatordefinedvalue/init%28_%29-2lzjt.md)
  Creates a value containing the specified Boolean.
- [init(Double)](./creatordefinedvalue/init%28_%29-40q72.md)
  Creates a value containing the specified double-precision number.
- [init(String)](./creatordefinedvalue/init%28_%29-5y6lm.md)
  Creates a value containing the specified string.
- [init(Int)](./creatordefinedvalue/init%28_%29-61sg1.md)
  Creates a value containing the specified integer.
- [init([AIModelAsset.Metadata.CreatorDefinedValue])](./creatordefinedvalue/init%28_%29-9xsmm.md)
  Creates a value containing the specified array.
### Default Implementations
- [CustomStringConvertible Implementations](./creatordefinedvalue/customstringconvertible-implementations.md)

## Relationships

### Conforms To
- [Copyable](../../../Swift/copyable.md)
- [CustomStringConvertible](../../../Swift/customstringconvertible.md)
- [Equatable](../../../Swift/equatable.md)
- [Escapable](../../../Swift/escapable.md)
- [ExpressibleByArrayLiteral](../../../Swift/expressiblebyarrayliteral.md)
- [ExpressibleByBooleanLiteral](../../../Swift/expressiblebybooleanliteral.md)
- [ExpressibleByDictionaryLiteral](../../../Swift/expressiblebydictionaryliteral.md)
- [ExpressibleByExtendedGraphemeClusterLiteral](../../../Swift/expressiblebyextendedgraphemeclusterliteral.md)
- [ExpressibleByFloatLiteral](../../../Swift/expressiblebyfloatliteral.md)
- [ExpressibleByIntegerLiteral](../../../Swift/expressiblebyintegerliteral.md)
- [ExpressibleByStringLiteral](../../../Swift/expressiblebystringliteral.md)
- [ExpressibleByUnicodeScalarLiteral](../../../Swift/expressiblebyunicodescalarliteral.md)
- [Hashable](../../../Swift/hashable.md)
- [Sendable](../../../Swift/sendable.md)
- [SendableMetatype](../../../Swift/sendablemetatype.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/aimodelasset/metadata-swift.struct/creatordefinedvalue)*
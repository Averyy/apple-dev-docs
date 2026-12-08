# SecAFPServerSignature

**Framework**: Security  
**Kind**: typealias  
**Role**: Type Alias

Represents a 16-byte Apple File Protocol server signature block.

**Availability**:
- iOS 2.0+
- iPadOS 2.0+
- Mac Catalyst 13.0+ - Deprecated in 13.0
- macOS 10.0+
- tvOS 9.0+
- visionOS 1.0+
- watchOS 2.0+

> **Deprecated**: Use internet password items instead of AppleShare password items.

## Declaration

```swift
typealias SecAFPServerSignature = (UInt8, UInt8, UInt8, UInt8, UInt8, UInt8, UInt8, UInt8, UInt8, UInt8, UInt8, UInt8, UInt8, UInt8, UInt8, UInt8)
```

```c
typedef UInt8[16] SecAFPServerSignature;
```

## Discussion

This type represents a 16-byte Apple File Protocol server signature block. You can use a value of this type with the keychain item attribute constant [`SecItemAttr.signatureItemAttr`](./secitemattr/signatureitemattr.md) to specify an Apple File Protocol server signature.


---

*[View on Apple Developer](https://developer.apple.com/documentation/security/secafpserversignature)*
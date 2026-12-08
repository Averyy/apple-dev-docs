# certificationDeclaration

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

The certification declaration of the device.  This is a DER-encoded string representing a CMS-formatted certification declaration.

**Availability**:
- iOS 16.4+
- iPadOS 16.4+
- Mac Catalyst 16.4+
- macOS 13.3+
- tvOS 16.4+
- visionOS 1.0+
- watchOS 9.4+

## Declaration

```swift
var certificationDeclaration: Data { get }
```

```objc
@property (nonatomic, copy, readonly) NSData * certificationDeclaration;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdeviceattestationinfo/certificationdeclaration)*
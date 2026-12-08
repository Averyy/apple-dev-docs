# objCType

**Framework**: Foundation  
**Kind**: property  
**Role**: Instance Property

A C string containing the Objective-C type of the data contained in the value object.

**Availability**:
- iOS 2.0+
- iPadOS 2.0+
- Mac Catalyst 13.0+
- macOS 10.0+
- tvOS 9.0+
- visionOS 1.0+
- watchOS 2.0+

## Declaration

```swift
var objCType: UnsafePointer<CChar> { get }
```

```objc
@property (readonly) const char * objCType;
```

## Discussion

This property provides the same string produced by the `@encode()` compiler directive.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/nsvalue/objctype)*
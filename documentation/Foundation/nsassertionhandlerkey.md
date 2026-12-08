# NSAssertionHandlerKey

**Framework**: Foundation  
**Kind**: var  
**Role**: Global Variable

A key with a corresponding value in the thread dictionary.

**Availability**:
- iOS 4.0+
- iPadOS 4.0+
- Mac Catalyst 13.1+
- macOS 10.6+
- tvOS 9.0+
- visionOS 1.0+
- watchOS 2.0+

## Declaration

```swift
let NSAssertionHandlerKey: String
```

```c
extern NSString * const NSAssertionHandlerKey;
```

## Discussion

If you need to customize the behavior of `NSAssertionHandler`, create a subclass, overriding [`handleFailureInMethod:object:file:lineNumber:description:`](./nsassertionhandler/handlefailureinmethod_object_file_linenumber_description_.md) and [`handleFailureInFunction:file:lineNumber:description:`](./nsassertionhandler/handlefailureinfunction_file_linenumber_description_.md), and install your instance into the current thread’s attributes dictionary with this key.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/nsassertionhandlerkey)*
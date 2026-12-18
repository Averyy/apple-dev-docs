# MTRLogCallback

**Framework**: Matter  
**Kind**: typealias  
**Role**: Type Alias

A handler that the Matter framework calls to deliver a log message, along with its log type and module name.

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.1+
- macOS 13.0+
- tvOS 16.0+
- visionOS 1.0+
- watchOS 9.0+

## Declaration

```swift
typealias MTRLogCallback = (MTRLogType, String, String) -> Void
```

```c
typedef void (^)(enum MTRLogType, NSString *, NSString *) MTRLogCallback;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrlogcallback)*
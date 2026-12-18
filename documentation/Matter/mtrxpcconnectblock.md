# MTRXPCConnectBlock

**Framework**: Matter  
**Kind**: typealias  
**Role**: Type Alias

A handler that returns a connection to an XPC listener that serves shared device controllers.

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
typealias MTRXPCConnectBlock = () -> NSXPCConnection
```

```c
typedef NSXPCConnection *(^)(void) MTRXPCConnectBlock;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrxpcconnectblock)*
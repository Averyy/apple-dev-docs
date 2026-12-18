# MTRNOCChainGenerationCompleteHandler

**Framework**: Matter  
**Kind**: typealias  
**Role**: Type Alias

A handler that receives a generated node operational certificate (NOC) chain, along with an optional identity protection key and admin subject.

**Availability**:
- iOS 16.1+ - Deprecated in 16.4
- iPadOS 16.1+ - Deprecated in 16.4
- Mac Catalyst 16.1+ - Deprecated in 16.4
- macOS 13.0+ - Deprecated in 13.3
- tvOS 16.1+ - Deprecated in 16.4
- visionOS 1.0+ - Deprecated in 1.0
- watchOS 9.1+ - Deprecated in 9.4

> **Deprecated**: MTRNOCChainIssuer is deprecated

## Declaration

```swift
typealias MTRNOCChainGenerationCompleteHandler = (Data, Data, Data, Data?, NSNumber?, NSErrorPointer) -> Void
```

```c
typedef void (^)(NSData *, NSData *, NSData *, NSData *, NSNumber *, NSError **) MTRNOCChainGenerationCompleteHandler;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrnocchaingenerationcompletehandler)*
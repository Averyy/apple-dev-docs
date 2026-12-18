# init

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Creates subscribe parameters with placeholder intervals for backward compatibility.

**Availability**:
- iOS 16.1+ - Deprecated in 16.4
- iPadOS 16.1+ - Deprecated in 16.4
- Mac Catalyst 16.1+ - Deprecated in 16.4
- macOS 13.0+ - Deprecated in 13.3
- tvOS 16.1+ - Deprecated in 16.4
- visionOS 1.0+ - Deprecated in 1.0
- watchOS 9.1+ - Deprecated in 9.4

## Declaration

```objc
- (instancetype) init;
```

## Discussion

The `init` and `new` methods exist for now, for backward compatibility, and initialize with `minInterval` set to 1 and `maxInterval` set to 0, which does not work on its own. If you create `MTRSubscribeParams` through `init`, use only the (deprecated) APIs that take a separate `minInterval` and `maxInterval`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrsubscribeparams/init)*
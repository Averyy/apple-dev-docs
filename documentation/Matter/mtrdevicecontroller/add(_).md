# add(_:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Add a server endpoint for this controller.  The endpoint starts off enabled.

**Availability**:
- iOS 17.6+
- iPadOS 17.6+
- Mac Catalyst 17.6+
- macOS 14.6+
- tvOS 17.6+
- visionOS 1.0+
- watchOS 10.6+

## Declaration

```swift
func add(_ endpoint: MTRServerEndpoint) -> Bool
```

```objc
- (BOOL) addServerEndpoint:(MTRServerEndpoint *) endpoint;
```

## Discussion

Will fail in the following cases:

1. There is already an endpoint defined with the given endpoint id.
2. There are too many endpoints defined already.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontroller/add(_:))*
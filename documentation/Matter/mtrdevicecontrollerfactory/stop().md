# stop()

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Stop the controller factory. This will shut down any outstanding controllers as part of the factory stopping.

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
func stop()
```

```objc
- (void) stopControllerFactory;
```

## Discussion

Repeated calls to stopControllerFactory without calls to startControllerFactory in between are NO-OPs.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerfactory/stop())*
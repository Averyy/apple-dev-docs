# isForPreferredNetwork

**Framework**: ThreadNetwork  
**Kind**: property  
**Role**: Instance Property

A Boolean value that indicates whether these credentials belong to the preferred network.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 13.0+
- visionOS 27.3+
- watchOS 27.3+

## Declaration

```swift
var isForPreferredNetwork: Bool { get }
```

```objc
@property (nonatomic, assign, readonly) BOOL isForPreferredNetwork;
```

## Discussion

`YES` when this nearby network is the user/system-preferred network to join, `NO` otherwise.

> **Note**: The value is a snapshot and doesn’t update if the preferred network changes.


---

*[View on Apple Developer](https://developer.apple.com/documentation/threadnetwork/thnearbynetworkcredentials/isforpreferrednetwork)*
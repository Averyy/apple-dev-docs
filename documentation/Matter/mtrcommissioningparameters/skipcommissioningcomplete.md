# skipCommissioningComplete

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

Only perform the PASE steps of commissioning. If set to YES, commissioning will be completed by another admin on the network.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+
- Mac Catalyst 17.0+
- macOS 14.0+
- tvOS 17.0+
- visionOS 1.0+
- watchOS 10.0+

## Declaration

```swift
var skipCommissioningComplete: Bool { get set }
```

```objc
@property (nonatomic, assign) BOOL skipCommissioningComplete;
```

## Discussion

Defaults to NO.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcommissioningparameters/skipcommissioningcomplete)*
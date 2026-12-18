# ipk

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

The identity protection key (IPK) to use for the controller’s fabric.

**Availability**:
- iOS 16.1+
- iPadOS 16.1+
- Mac Catalyst 16.1+
- macOS 13.0+
- tvOS 16.1+
- visionOS 1.0+
- watchOS 9.1+

## Declaration

```swift
var ipk: Data { get }
```

```objc
@property (nonatomic, copy, readonly) NSData * ipk;
```

## Discussion

You can change the IPK from the one that the last controller on this fabric used, if you have distributed the new IPK to all the devices that the controller wants to interact with.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerstartupparams/ipk)*
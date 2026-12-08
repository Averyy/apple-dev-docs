# deviceAttestationDelegate

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

An optional delegate that can be notified upon completion of device attestation.  See documentation for MTRDeviceAttestationDelegate for details.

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
var deviceAttestationDelegate: (any MTRDeviceAttestationDelegate)? { get set }
```

```objc
@property (nonatomic, strong, nullable) id<MTRDeviceAttestationDelegate> deviceAttestationDelegate;
```

## Discussion

The delegate methods will be invoked on an arbitrary thread.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcommissioningparameters/deviceattestationdelegate)*
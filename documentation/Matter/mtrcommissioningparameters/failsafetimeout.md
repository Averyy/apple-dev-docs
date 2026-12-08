# failSafeTimeout

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

The timeout, in seconds, to set for the fail-safe when calling into the deviceAttestationDelegate and waiting for it to respond.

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
@NSCopying
var failSafeTimeout: NSNumber? { get set }
```

```objc
@property (nonatomic, copy, nullable) NSNumber * failSafeTimeout;
```

## Discussion

If nil, the fail-safe will not be extended before calling into the deviceAttestationDelegate.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcommissioningparameters/failsafetimeout)*
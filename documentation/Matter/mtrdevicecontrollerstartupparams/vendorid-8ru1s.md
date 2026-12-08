# vendorID

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

Vendor ID (allocated by the Connectivity Standards Alliance) for this controller.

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
var vendorID: NSNumber? { get set }
```

```objc
@property (nonatomic, copy, nullable) NSNumber * vendorID;
```

## Discussion

If not nil, must not be the “standard” vendor id (0).

When creating a new fabric:

- Must not be nil.

When using an existing fabric:

- Will override existing value if not nil. Otherwise existing value will be used.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerstartupparams/vendorid-8ru1s)*
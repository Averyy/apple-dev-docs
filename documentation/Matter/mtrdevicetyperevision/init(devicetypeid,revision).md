# init(deviceTypeID:revision:)

**Framework**: Matter  
**Kind**: init  
**Role**: Initializer

The provided deviceTypeID must be in the range 0xVVVV0000-0xVVVVBFFF, where VVVV is the vendor identifier (0 for standard device types).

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
init?(deviceTypeID: NSNumber, revision: NSNumber)
```

```objc
- (instancetype) initWithDeviceTypeID:(NSNumber *) deviceTypeID revision:(NSNumber *) revision;
```

## Discussion

The provided deviceTypeRevision must be in the range 1-65535.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicetyperevision/init(devicetypeid:revision:))*
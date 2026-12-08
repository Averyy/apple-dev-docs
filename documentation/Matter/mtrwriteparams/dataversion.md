# dataVersion

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

Sets the data version for the Write Request for the interaction.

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
@NSCopying
var dataVersion: NSNumber? { get set }
```

```objc
@property (nonatomic, copy, nullable) NSNumber * dataVersion;
```

## Discussion

If not nil, the write will only succeed if the current data version of the cluster matches the provided data version.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrwriteparams/dataversion)*
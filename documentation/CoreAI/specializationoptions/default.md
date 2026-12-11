# default

**Framework**: Core AI  
**Kind**: property  
**Role**: Type Property

Options that allow the model to use all available compute units.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+
- watchOS 27.0+

## Declaration

```swift
static let `default`: SpecializationOptions
```

## Discussion

The specialization process selects the combination of compute units that minimizes inference latency.

## See Also

### Using preset options
- [static let cpuOnly: SpecializationOptions](./cpuonly.md)
  Options that restrict compute to the CPU only.


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/specializationoptions/default)*
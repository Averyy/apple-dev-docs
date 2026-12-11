---
url: "https://swiftpackageindex.com/apple/swift-configuration/main/documentation/configuration/foundation/date/configint"
framework: "swift-configuration/Configuration"
---

# configInt

**Framework**: swift-configuration/Configuration  
**Kind**: property  
**Role**: Instance Property

The date as a Unix timestamp, in whole seconds since 00:00:00 UTC on 1 January 1970.

**Availability**:
- iOS 18.0+
- macOS 15.0+
- tvOS 18.0+
- visionOS 2.0+
- watchOS 11.0+

## Declaration

```swift
var configInt: Int { get }
```

## Discussion

Fractional seconds are rounded down, and dates outside the range of `Int` are clamped to `Int.min` or `Int.max`.


---

*[View on Swift Package Index](https://swiftpackageindex.com/apple/swift-configuration/main/documentation/configuration/foundation/date/configint)*
---
url: "https://swiftpackageindex.com/apple/swift-log/main/documentation/logging/streamloghandler/escapewhitespace"
framework: "swift-log/Logging"
---

# escapeWhitespace

**Framework**: swift-log/Logging  
**Kind**: property  
**Role**: Instance Property

Whether the handler escapes line feed, carriage return, and tab as `\n`, `\r`, and `\t`.

## Declaration

```swift
var escapeWhitespace: Bool { get set }
```

## Discussion

Defaults to `true`, so each [`log(event:)`](./log%28event%29.md) call writes one line. If `false`, an entry can span several lines. Array and dictionary metadata values stay escaped. The handler always escapes the other control characters.


---

*[View on Swift Package Index](https://swiftpackageindex.com/apple/swift-log/main/documentation/logging/streamloghandler/escapewhitespace)*
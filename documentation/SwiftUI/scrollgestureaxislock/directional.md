# directional

**Framework**: SwiftUI  
**Kind**: property  
**Role**: Type Property

Scroll gestures are locked to their predominant axis.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- visionOS 27.3+
- watchOS 27.3+

## Declaration

```swift
static var directional: ScrollGestureAxisLock { get }
```

## Discussion

On watchOS, this affects only touch panning, as Digital Crown scrolling already moves along only one axis.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swiftui/scrollgestureaxislock/directional)*
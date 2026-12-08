# snippetContentMargins

**Framework**: SwiftUI  
**Kind**: property  
**Role**: Instance Property

The default content margins of the snippet being rendered.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- tvOS 27.3+
- visionOS 27.3+
- watchOS 27.3+

## Declaration

```swift
var snippetContentMargins: EdgeInsets { get }
```

## Discussion

The value is the same whether or not the snippet applies it: after `EntitySnippetContent/contentMarginsDisabled(_:)`, use it with `padding(_:)` to apply the margins to part of your view. It is zero for snippets that don’t apply content margins.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swiftui/environmentvalues/snippetcontentmargins)*
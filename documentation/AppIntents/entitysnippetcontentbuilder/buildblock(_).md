# buildBlock(_:)

**Framework**: App Intents  
**Kind**: method  
**Role**: Type Method

Creates a snippet from a single view declaration.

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
static func buildBlock<C>(_ content: C) -> some EntitySnippetContent<Entity> where Entity == C.Entity, C : EntitySnippetContent
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/appintents/entitysnippetcontentbuilder/buildblock(_:))*
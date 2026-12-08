# capabilities

**Framework**: Foundation Models  
**Kind**: property  
**Role**: Instance Property  
**Required**: Yes

The capabilities of this language model.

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
var capabilities: LanguageModelCapabilities { get }
```

## Discussion

If a developer attempts to use capabilities that your model does not support, the system automatically throws an error for you instead of calling a respond method, like [`respond(to:options:)`](../languagemodelsession/respond%28to,options%29-6a2gb.md) or [`streamResponse(to:options:)`](../languagemodelsession/streamresponse%28to,options%29-2nlni.md).

## See Also

### Inspecting model capabilities
- [func supportsDataAttachmentType(UTType) async throws -> Bool](./supportsdataattachmenttype%28_%29.md)
- [func supportsDataEntryType(UTType) async throws -> Bool](./supportsdataentrytype%28_%29.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/languagemodel/capabilities)*
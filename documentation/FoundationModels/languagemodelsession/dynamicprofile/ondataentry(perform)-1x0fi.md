# onDataEntry(perform:)

**Framework**: Foundation Models  
**Kind**: method  
**Role**: Instance Method

Runs an action whenever this dynamic profile produces a data entry.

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
func onDataEntry(perform action: nonisolated(nonsending) sending @escaping (Transcript.DataEntry) async throws -> Void) -> some LanguageModelSession.DynamicProfile
```

**Other overloads**:

```swift
@export(implementation)
func onDataEntry(perform action: nonisolated(nonsending) sending @escaping () async throws -> Void) -> some LanguageModelSession.DynamicProfile
```

## Discussion

Data entries are only produced by models that accept the entry’s content type through [`supportsDataEntryType(_:)`](../../languagemodel/supportsdataentrytype%28_%29.md).

When the `onDataEntry` closure throws an error, the caller’s `respond` or `response` propagates that error.

Use this to observe or log the custom data the model produces as it works toward a response.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/languagemodelsession/dynamicprofile/ondataentry(perform:)-1x0fi)*
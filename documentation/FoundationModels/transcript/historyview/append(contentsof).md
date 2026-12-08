# append(contentsOf:)

**Framework**: Foundation Models  
**Kind**: method  
**Role**: Instance Method

Adds the entries of a sequence to the end of the history view.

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
mutating func append(contentsOf newElements: some Sequence<Transcript.Entry>)
```

## Parameters

- `newElements`: The entries to append, in order.

## See Also

### Modifying history
- [func append(Transcript.Entry)](./append%28_%29.md)
  Adds an entry to the end of the history view.
- [Transcript.HistoryView.Element](./element.md)
  The type of entry the view contains.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/transcript/historyview/append(contentsof:))*
# renameInput(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Renames the input at a specified index.

**Availability**:
- iOS 16.4+
- iPadOS 16.4+
- Mac Catalyst 16.4+
- macOS 13.3+
- tvOS 16.4+
- visionOS 1.0+
- watchOS 9.4+

## Declaration

```swift
func renameInput(with params: MTRMediaInputClusterRenameInputParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func renameInput(with params: MTRMediaInputClusterRenameInputParams) async throws
```

```objc
- (void) renameInputWithParams:(MTRMediaInputClusterRenameInputParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRMediaInputClusterRenameInputParams`](../mtrmediainputclusterrenameinputparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustermediainput/renameinput(with:completion:))*
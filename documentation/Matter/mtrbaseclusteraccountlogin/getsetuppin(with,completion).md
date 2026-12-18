# getSetupPIN(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Returns a setup PIN when the content app and the commissionee share the same active user account.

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
func getSetupPIN(with params: MTRAccountLoginClusterGetSetupPINParams, completion: @escaping @Sendable (MTRAccountLoginClusterGetSetupPINResponseParams?, (any Error)?) -> Void)
```

```swift
func setupPIN(with params: MTRAccountLoginClusterGetSetupPINParams) async throws -> MTRAccountLoginClusterGetSetupPINResponseParams
```

```objc
- (void) getSetupPINWithParams:(MTRAccountLoginClusterGetSetupPINParams *) params completion:(void (^)(MTRAccountLoginClusterGetSetupPINResponseParams *data, NSError *error)) completion;
```

## Discussion

The command determines whether the active user account of the given content app matches the active user account of a given commissionee. When it does, the command returns a setup PIN that you can use for passcode-authenticated session establishment (PASE) with the commissionee.

## Parameters

- `params`: The parameters of the command, as an [`MTRAccountLoginClusterGetSetupPINParams`](../mtraccountloginclustergetsetuppinparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRAccountLoginClusterGetSetupPINResponseParams`](../mtraccountloginclustergetsetuppinresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusteraccountlogin/getsetuppin(with:completion:))*
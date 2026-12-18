# hideApp(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Hides the app.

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
func hideApp(with params: MTRApplicationLauncherClusterHideAppParams?, completion: @escaping @Sendable (MTRApplicationLauncherClusterLauncherResponseParams?, (any Error)?) -> Void)
```

```swift
func hideApp(with params: MTRApplicationLauncherClusterHideAppParams?) async throws -> MTRApplicationLauncherClusterLauncherResponseParams
```

```objc
- (void) hideAppWithParams:(MTRApplicationLauncherClusterHideAppParams *) params completion:(void (^)(MTRApplicationLauncherClusterLauncherResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRApplicationLauncherClusterHideAppParams`](../mtrapplicationlauncherclusterhideappparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRApplicationLauncherClusterLauncherResponseParams`](../mtrapplicationlauncherclusterlauncherresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterapplicationlauncher/hideapp(with:completion:))*
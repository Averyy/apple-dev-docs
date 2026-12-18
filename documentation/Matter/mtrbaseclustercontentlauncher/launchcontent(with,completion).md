# launchContent(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Launches the specified content, optionally with search criteria.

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
func launchContent(with params: MTRContentLauncherClusterLaunchContentParams, completion: @escaping @Sendable (MTRContentLauncherClusterLauncherResponseParams?, (any Error)?) -> Void)
```

```swift
func launchContent(with params: MTRContentLauncherClusterLaunchContentParams) async throws -> MTRContentLauncherClusterLauncherResponseParams
```

```objc
- (void) launchContentWithParams:(MTRContentLauncherClusterLaunchContentParams *) params completion:(void (^)(MTRContentLauncherClusterLauncherResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRContentLauncherClusterLaunchContentParams`](../mtrcontentlauncherclusterlaunchcontentparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRContentLauncherClusterLauncherResponseParams`](../mtrcontentlauncherclusterlauncherresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustercontentlauncher/launchcontent(with:completion:))*
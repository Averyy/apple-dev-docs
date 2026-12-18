# launchURL(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Launches content from a specified URL.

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
func launchURL(with params: MTRContentLauncherClusterLaunchURLParams, completion: @escaping @Sendable (MTRContentLauncherClusterLauncherResponseParams?, (any Error)?) -> Void)
```

```swift
func launchURL(with params: MTRContentLauncherClusterLaunchURLParams) async throws -> MTRContentLauncherClusterLauncherResponseParams
```

```objc
- (void) launchURLWithParams:(MTRContentLauncherClusterLaunchURLParams *) params completion:(void (^)(MTRContentLauncherClusterLauncherResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRContentLauncherClusterLaunchURLParams`](../mtrcontentlauncherclusterlaunchurlparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRContentLauncherClusterLauncherResponseParams`](../mtrcontentlauncherclusterlauncherresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustercontentlauncher/launchurl(with:completion:))*
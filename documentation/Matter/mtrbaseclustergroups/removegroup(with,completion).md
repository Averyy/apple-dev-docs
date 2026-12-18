# removeGroup(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Removes the server endpoint’s membership, if any, in a particular group.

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
func removeGroup(with params: MTRGroupsClusterRemoveGroupParams, completion: @escaping @Sendable (MTRGroupsClusterRemoveGroupResponseParams?, (any Error)?) -> Void)
```

```swift
func removeGroup(with params: MTRGroupsClusterRemoveGroupParams) async throws -> MTRGroupsClusterRemoveGroupResponseParams
```

```objc
- (void) removeGroupWithParams:(MTRGroupsClusterRemoveGroupParams *) params completion:(void (^)(MTRGroupsClusterRemoveGroupResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: An [`MTRGroupsClusterRemoveGroupParams`](../mtrgroupsclusterremovegroupparams.md) object that contains the command’s parameters, including the group ID.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRGroupsClusterRemoveGroupResponseParams`](../mtrgroupsclusterremovegroupresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustergroups/removegroup(with:completion:))*
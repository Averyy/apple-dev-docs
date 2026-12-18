# viewGroup(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Requests the name string for a particular group.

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
func viewGroup(with params: MTRGroupsClusterViewGroupParams, completion: @escaping @Sendable (MTRGroupsClusterViewGroupResponseParams?, (any Error)?) -> Void)
```

```swift
func viewGroup(with params: MTRGroupsClusterViewGroupParams) async throws -> MTRGroupsClusterViewGroupResponseParams
```

```objc
- (void) viewGroupWithParams:(MTRGroupsClusterViewGroupParams *) params completion:(void (^)(MTRGroupsClusterViewGroupResponseParams *data, NSError *error)) completion;
```

## Discussion

The server responds with a `ViewGroupResponse` command that contains the name string.

## Parameters

- `params`: An [`MTRGroupsClusterViewGroupParams`](../mtrgroupsclusterviewgroupparams.md) object that contains the command’s parameters, including the group ID.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRGroupsClusterViewGroupResponseParams`](../mtrgroupsclusterviewgroupresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustergroups/viewgroup(with:completion:))*
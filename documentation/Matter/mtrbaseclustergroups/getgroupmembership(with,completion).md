# getGroupMembership(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Queries the group membership of the server endpoint.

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
func getGroupMembership(with params: MTRGroupsClusterGetGroupMembershipParams, completion: @escaping @Sendable (MTRGroupsClusterGetGroupMembershipResponseParams?, (any Error)?) -> Void)
```

```swift
func groupMembership(with params: MTRGroupsClusterGetGroupMembershipParams) async throws -> MTRGroupsClusterGetGroupMembershipResponseParams
```

```objc
- (void) getGroupMembershipWithParams:(MTRGroupsClusterGetGroupMembershipParams *) params completion:(void (^)(MTRGroupsClusterGetGroupMembershipResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: An [`MTRGroupsClusterGetGroupMembershipParams`](../mtrgroupsclustergetgroupmembershipparams.md) object that contains the command’s parameters, including the list of groups to query.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRGroupsClusterGetGroupMembershipResponseParams`](../mtrgroupsclustergetgroupmembershipresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustergroups/getgroupmembership(with:completion:))*
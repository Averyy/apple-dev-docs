# addGroupIfIdentifying(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Adds the endpoint to a group, if the endpoint is currently identifying itself.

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
func addGroupIfIdentifying(with params: MTRGroupsClusterAddGroupIfIdentifyingParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func addGroupIfIdentifying(with params: MTRGroupsClusterAddGroupIfIdentifyingParams) async throws
```

```objc
- (void) addGroupIfIdentifyingWithParams:(MTRGroupsClusterAddGroupIfIdentifyingParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: An [`MTRGroupsClusterAddGroupIfIdentifyingParams`](../mtrgroupsclusteraddgroupifidentifyingparams.md) object that contains the command’s parameters, including the group ID and name.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustergroups/addgroupifidentifying(with:completion:))*
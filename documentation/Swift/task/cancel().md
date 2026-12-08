# cancel()

**Framework**: Swift  
**Kind**: method  
**Role**: Instance Method

Cancels this task.

**Availability**:
- iOS 13.0+
- iPadOS 13.0+
- Mac Catalyst 13.0+
- macOS 10.15+
- tvOS 13.0+
- visionOS 1.0+
- watchOS 6.0+

## Declaration

```swift
func cancel()
```

Available when `Success` conforms to `Sendable` and `Failure` conforms to `Error`.

## Discussion

Cancelling a task has three primary effects:

- It flags the task as canceled.
- It causes any active cancellation handlers on the task to run, once.
- It cancels any child tasks and task groups of the task, including those created in the future. If those tasks have cancellation handlers, they also are triggered.

Task cancellation is cooperative and idempotent.

Cancelling a task does not automatically cause arbitrary functions on the task to stop running or throw errors. A function *may* choose to react to cancellation by ending its work early, and it is conventional to signal that to callers by throwing `CancellationError`. However, a function that doesn’t specifically check for cancellation will run to completion normally, even if the task it is running on is canceled. However, that function might still end early if it calls other code that handles cancellation by throwing and that function doesn’t handle the error.

It’s safe to cancel a task from any task or thread. It’s safe for multiple tasks or threads to cancel the same task at the same time. Cancelling a task that has already been canceled has no additional effect.

`cancel` may need to acquire locks and synchronously run arbitrary cancellation-handler code associated with the canceled task. To reduce the risk of deadlock, it is recommended that callers release any locks they might be holding before they call cancel.

If the task has already run past the last point where it could have performed a cancellation check, cancelling it may have no observable effects.

> **See Also**: `Task.checkCancellation()`

> **See Also**: `withTaskCancellationHandler(operation:onCancel:isolation:)`

## See Also

### Task Cancellation
- [static var isCancelled: Bool](./iscancelled-swift.type.property.md)
  A Boolean value that indicates whether the task should stop executing.
- [static func checkCancellation() throws](./checkcancellation%28%29.md)
  Throws an error if the task was canceled.
- [struct CancellationError](../cancellationerror.md)
  An error that indicates a task was canceled.
- [func withTaskCancellationHandler<Return, Failure>(operation: nonisolated(nonsending) () async throws(Failure) -> Return, onCancel: sending () -> Void) async throws(Failure) -> Return](../withtaskcancellationhandler%28operation,oncancel%29.md)
  Execute an operation with a cancellation handler that’s immediately invoked if the current task is canceled.
- [func withTaskCancellationHandler<T>(operation: () async throws -> T, onCancel: () -> Void, isolation: isolated (any Actor)?) async rethrows -> T](../withtaskcancellationhandler%28operation,oncancel,isolation%29.md)
  Execute an operation with a cancellation handler that’s immediately invoked if the current task is canceled.
- [func withTaskCancellationShield<Value, Failure>(operation: nonisolated(nonsending) () async throws(Failure) -> Value) async throws(Failure) -> Value](../withtaskcancellationshield%28operation%29-8zlgh.md)
  Enters a scope in which a task cancellation shield is active.
- [func withTaskCancellationShield<Value, Failure>(operation: () throws(Failure) -> Value) throws(Failure) -> Value](../withtaskcancellationshield%28operation%29-2lzl8.md)
  Enters a scope in which a task cancellation shield is active.
- [static var hasActiveCancellationShield: Bool](./hasactivecancellationshield.md)
  Checks if the current task is executing in a scope with a task cancellation shield activated by the `withTaskCancellationShield(operation:)-(()->Value)` function.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/task/cancel())*
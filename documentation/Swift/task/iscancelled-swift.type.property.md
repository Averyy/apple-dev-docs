# isCancelled

**Framework**: Swift  
**Kind**: property  
**Role**: Type Property

A Boolean value that indicates whether the task should stop executing.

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
static var isCancelled: Bool { get }
```

Available when `Success` is `Never` and `Failure` is `Never`.

## Discussion

After the value of this property becomes `true`, it remains `true` indefinitely. There is no way to uncancel a task.

### Interaction with Task Cancellation Shields

Cancellation may be suppressed by an active task cancellation shield (`withTaskCancellationShield(operation:)-(()->Value)`), which may cause `isCancelled` to return `false` even though the task has been cancelled externally.

> **See Also**: [`checkCancellation()`](./checkcancellation%28%29.md)

> **See Also**: `withTaskCancellationShield(operation:)-(()->Value)`

## See Also

### Task Cancellation
- [func cancel()](./cancel%28%29.md)
  Cancels this task.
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

*[View on Apple Developer](https://developer.apple.com/documentation/swift/task/iscancelled-swift.type.property)*
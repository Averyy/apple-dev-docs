# CancellationError

**Framework**: Swift  
**Kind**: struct  
**Role**: Structure

An error that indicates a task was canceled.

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
struct CancellationError
```

## Overview

This error is also thrown automatically by `Task.checkCancellation()`, if the current task has been canceled.

## Topics

### Initializers
- [init()](./cancellationerror/init%28%29.md)

## Relationships

### Conforms To
- [Error](./error.md)
- [Sendable](./sendable.md)
- [SendableMetatype](./sendablemetatype.md)

## See Also

### Task Cancellation
- [static var isCancelled: Bool](./task/iscancelled-swift.type.property.md)
  A Boolean value that indicates whether the task should stop executing.
- [func cancel()](./task/cancel%28%29.md)
  Cancels this task.
- [static func checkCancellation() throws](./task/checkcancellation%28%29.md)
  Throws an error if the task was canceled.
- [func withTaskCancellationHandler<Return, Failure>(operation: nonisolated(nonsending) () async throws(Failure) -> Return, onCancel: sending () -> Void) async throws(Failure) -> Return](./withtaskcancellationhandler%28operation,oncancel%29.md)
  Execute an operation with a cancellation handler that’s immediately invoked if the current task is canceled.
- [func withTaskCancellationHandler<T>(operation: () async throws -> T, onCancel: () -> Void, isolation: isolated (any Actor)?) async rethrows -> T](./withtaskcancellationhandler%28operation,oncancel,isolation%29.md)
  Execute an operation with a cancellation handler that’s immediately invoked if the current task is canceled.
- [func withTaskCancellationShield<Value, Failure>(operation: nonisolated(nonsending) () async throws(Failure) -> Value) async throws(Failure) -> Value](./withtaskcancellationshield%28operation%29-8zlgh.md)
  Enters a scope in which a task cancellation shield is active.
- [func withTaskCancellationShield<Value, Failure>(operation: () throws(Failure) -> Value) throws(Failure) -> Value](./withtaskcancellationshield%28operation%29-2lzl8.md)
  Enters a scope in which a task cancellation shield is active.
- [static var hasActiveCancellationShield: Bool](./task/hasactivecancellationshield.md)
  Checks if the current task is executing in a scope with a task cancellation shield activated by the `withTaskCancellationShield(operation:)-(()->Value)` function.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/cancellationerror)*
# Subprogress

**Framework**: Foundation  
**Kind**: struct  
**Role**: Structure

Subprogress is used to establish parent-child relationship between two instances of `ProgressManager`.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+
- watchOS 27.0+

## Declaration

```swift
struct Subprogress
```

## Overview

Subprogress is returned from a call to `subprogress(assigningCount:)` by a parent ProgressManager. A child ProgressManager is then returned by calling `start(totalCount:)` on a Subprogress.

## Topics

### Creating a progress manager
- [func start(totalCount: Int?) -> ProgressManager](./subprogress/start%28totalcount%29.md)
  Instantiates a ProgressManager which is a child to the parent from which `self` is returned.

## Relationships

### Conforms To
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Progress
- [class ProgressManager](./progressmanager.md)
  An object that conveys ongoing progress to the user for a specified task.
- [class ProgressReporter](./progressreporter.md)
  ProgressReporter is a wrapper for ProgressManager that carries information about ProgressManager.
- [protocol ProgressReporting](./progressreporting.md)
  An interface for objects that report progress using a single progress instance.
- [class Progress](./progress.md)
  An object that conveys ongoing progress to the user for a specified task.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/subprogress)*
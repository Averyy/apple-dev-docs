# addChild(_:withPendingUnitCount:)

**Framework**: Foundation  
**Kind**: method  
**Role**: Instance Method

Adds a process object as a suboperation of a progress tree.

**Availability**:
- iOS 9.0+
- iPadOS 9.0+
- Mac Catalyst 13.1+
- macOS 10.11+
- tvOS 9.0+
- visionOS 1.0+
- watchOS 2.0+

## Declaration

```swift
func addChild(_ child: Progress, withPendingUnitCount inUnitCount: Int64)
```

```objc
- (void) addChild:(NSProgress *) child withPendingUnitCount:(int64_t) inUnitCount;
```

## Discussion

You assign the suboperation a portion of the receiver’s total unit count according to `inUnitCount`. For more information, see [Reporting Progress for Multiple Operations](../progress.md#Reporting-Progress-for-Multiple-Operations).

## Parameters

- `child`: The progress instance to add to the progress tree.
- `inUnitCount`: The number of units of work for the new suboperation to complete.

## See Also

### Accessing the Current Progress Object
- [class func current() -> Progress?](./current%28%29.md)
  Returns the progress instance, if any.
- [func becomeCurrent(withPendingUnitCount: Int64)](./becomecurrent%28withpendingunitcount%29.md)
  Sets the progress object as the current object of the current thread, and assigns the amount of work for the next suboperation progress object to perform.
- [func performAsCurrent<ReturnType>(withPendingUnitCount: Int64, using: () throws -> ReturnType) rethrows -> ReturnType](./performascurrent%28withpendingunitcount,using%29.md)
  Retrieves the current thread’s progress object, executes the specified block, and increments the progress object by the specified units of work.
- [func resignCurrent()](./resigncurrent%28%29.md)
  Restores the previous progress object to become the current progress object on the thread.
- [- performAsCurrentWithPendingUnitCount:usingBlock:](../nsprogress/performascurrentwithpendingunitcount_usingblock_.md)
  Retrieves the current thread’s progress object, executes the specified block, and increments the progress object by the specified units of work.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/progress/addchild(_:withpendingunitcount:)-9yrs3)*
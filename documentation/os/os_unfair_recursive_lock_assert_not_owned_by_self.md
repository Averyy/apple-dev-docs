# os_unfair_recursive_lock_assert_not_owned_by_self

**Framework**: os  
**Kind**: func  
**Role**: Function

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- tvOS 27.3+
- visionOS 27.3+
- watchOS 27.3+

## Declaration

```c
extern void os_unfair_recursive_lock_assert_not_owned_by_self(const os_unfair_recursive_lock *lock);
```

## Discussion

Asserts that the calling thread is not the current owner of the specified unfair recursive lock.

If the lock is unlocked or owned by a different thread, this function returns.

If the lock is currently owned by the current thread, this function asserts and terminates the process.


---

*[View on Apple Developer](https://developer.apple.com/documentation/os/os_unfair_recursive_lock_assert_not_owned_by_self)*
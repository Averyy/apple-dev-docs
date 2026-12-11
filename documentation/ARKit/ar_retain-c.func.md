# ar_retain

**Framework**: ARKit  
**Kind**: func  
**Role**: Function

Adds a reference count to an ARKit object.

**Availability**:
- macOS
- visionOS 1.0+

## Declaration

```c
extern void *ar_retain(void *object);
```

## Parameters

- `object`: An ARKit.framework object.

## See Also

### Memory Management
- [ar_release](./ar_release-c.func.md)
  Releases a reference count on an ARKit object.


---

*[View on Apple Developer](https://developer.apple.com/documentation/arkit/ar_retain-c.func)*
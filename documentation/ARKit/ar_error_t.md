# ar_error_t

**Framework**: ARKit  
**Kind**: typealias  
**Role**: Type Alias

An error reported by ARKit.

**Availability**:
- macOS 26.0+
- visionOS 1.0+

## Declaration

```c
typedef NSObject<OS_ar_error> * ar_error_t;
```

## See Also

### Errors
- [ar_error_code_t](./ar_error_code_t.md)
  Codes that identify errors in ARKit.
- [ar_error_domain](./ar_error_domain.md)
  A string that indicates the error domain in Core Foundation.
- [ar_error_get_error_code](./ar_error_get_error_code.md)
  Gets the error code associated with an error.
- [ar_error_copy_cf_error](./ar_error_copy_cf_error.md)
  Copies a reference to a Core Foundation error object that represents the specified ARKit error.
- [AR_EXTERN_C_BEGIN](./ar_extern_c_begin.md)
- [AR_EXTERN_C_END](./ar_extern_c_end.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/arkit/ar_error_t)*
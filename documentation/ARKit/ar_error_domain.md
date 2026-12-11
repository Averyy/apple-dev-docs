# ar_error_domain

**Framework**: ARKit  
**Kind**: var  
**Role**: Global Variable

A string that indicates the error domain in Core Foundation.

**Availability**:
- macOS 26.0+
- visionOS 1.0+

## Declaration

```c
extern CFStringRef const ar_error_domain;
```

## See Also

### Errors
- [ar_error_t](./ar_error_t.md)
  An error reported by ARKit.
- [ar_error_code_t](./ar_error_code_t.md)
  Codes that identify errors in ARKit.
- [ar_error_get_error_code](./ar_error_get_error_code.md)
  Gets the error code associated with an error.
- [ar_error_copy_cf_error](./ar_error_copy_cf_error.md)
  Copies a reference to a Core Foundation error object that represents the specified ARKit error.
- [AR_EXTERN_C_BEGIN](./ar_extern_c_begin.md)
- [AR_EXTERN_C_END](./ar_extern_c_end.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/arkit/ar_error_domain)*
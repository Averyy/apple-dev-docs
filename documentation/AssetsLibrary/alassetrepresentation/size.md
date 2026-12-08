# size

**Framework**: Assets Library  
**Kind**: method  
**Role**: Instance Method

Returns the size in bytes of the file for the representation.

## Declaration

```objc
- (long long) size;
```

## Return Value

The size  in bytes of the file for the representation.

## Discussion

You typically use this method to allocate a buffer of the right size for [`getBytes:fromOffset:length:error:`](./getbytes_fromoffset_length_error_.md).

## See Also

### Getting raw data
- [- getBytes:fromOffset:length:error:](./getbytes_fromoffset_length_error_.md)
  Copies a specified range of bytes into a given buffer.


---

*[View on Apple Developer](https://developer.apple.com/documentation/assetslibrary/alassetrepresentation/size)*
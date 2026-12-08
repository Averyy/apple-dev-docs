# stringWithContentsOfURL:usedEncoding:error:

**Framework**: Foundation  
**Kind**: method  
**Role**: Type Method

Returns a string created by reading data from a given URL and returns by reference the encoding used to interpret the data.

**Availability**:
- iOS 2.0+
- iPadOS 2.0+
- Mac Catalyst 13.0+
- macOS 10.0+
- tvOS 9.0+
- visionOS 1.0+
- watchOS 2.0+

## Declaration

```objc
+ (instancetype) stringWithContentsOfURL:(NSURL *) url usedEncoding:(NSStringEncoding *) enc error:(NSError **) error;
```

## Return Value

A string created by reading data from `url`. If the URL can’t be opened or there is an encoding error, returns `nil`.

## Discussion

This method attempts to determine the encoding at `url`.

## Parameters

- `url`: The URL from which to read data.
- `enc`: Upon return, if `url` is read successfully, contains the encoding used to interpret the data. For possible values, see [`NSStringEncoding`](../nsstringencoding.md).
- `error`: If an error occurs, upon returns contains an `NSError` object that describes the problem. If you are not interested in possible errors, you may pass in `NULL`.

## See Also

### Creating and Initializing a String from an URL
- [+ stringWithContentsOfURL:encoding:error:](./stringwithcontentsofurl_encoding_error_.md)
  Returns a string created by reading data from a given URL interpreted using a given encoding.
- [convenience init(contentsOf: URL, encoding: UInt) throws](./init%28contentsof,encoding%29.md)
  Returns an `NSString` object initialized by reading data from a given URL interpreted using a given encoding.
- [convenience init(contentsOf: URL, usedEncoding: UnsafeMutablePointer<UInt>?) throws](./init%28contentsof,usedencoding%29.md)
  Returns an `NSString` object initialized by reading data from a given URL and returns by reference the encoding used to interpret the data.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/nsstring/stringwithcontentsofurl:usedencoding:error:)*
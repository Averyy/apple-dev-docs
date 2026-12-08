# dictionaryWithContentsOfURL:

**Framework**: Foundation  
**Kind**: method  
**Role**: Type Method

Creates a dictionary using the keys and values found in a resource specified by a given URL.

**Availability**:
- iOS 2.0+ - Deprecated in 27.3
- iPadOS 2.0+ - Deprecated in 27.3
- Mac Catalyst 13.1+ - Deprecated in 27.3
- macOS 10.0+ - Deprecated in 27.3
- tvOS 9.0+ - Deprecated in 27.3
- visionOS 1.0+ - Deprecated in 27.3
- watchOS 2.0+ - Deprecated in 27.3

> **Deprecated**: Use [`dictionaryWithContentsOfURL:error:`](./dictionarywithcontentsofurl_error_.md) instead.

## Declaration

```objc
+ (NSDictionary<id,id> *) dictionaryWithContentsOfURL:(NSURL *) url;
```

## Return Value

A new dictionary that contains the dictionary at `aURL`, or `nil` if there is an error or if the contents of the resource are an invalid representation of a dictionary.

## Discussion

The dictionary representation in the file identified by `aURL` must contain only property list objects (`NSString`, `NSData`, `NSDate`, `NSNumber`, `NSArray`, or `NSDictionary` objects). For more details, see [Property List Programming Guide](https://developer.apple.com/library/archive/documentation/Cocoa/Conceptual/PropertyLists/Introduction/Introduction.html#//apple_ref/doc/uid/10000048i). The objects contained by this dictionary are immutable, even if the dictionary is mutable.

## Parameters

- `url`: An URL that identifies a resource containing a string representation of a property list whose root object is a dictionary.

## See Also

### Creating a Dictionary from an External Source
- [+ dictionaryWithContentsOfURL:error:](./dictionarywithcontentsofurl_error_.md)
  Creates a dictionary using the keys and values found in a resource specified by a given URL.
- [convenience init?(contentsOf: URL)](./init%28contentsof%29.md)
  Initializes a newly allocated dictionary using the keys and values found at a given URL.
- [+ dictionaryWithContentsOfFile:](./dictionarywithcontentsoffile_.md)
  Creates a dictionary using the keys and values found in a file specified by a given path.
- [convenience init?(contentsOfFile: String)](./init%28contentsoffile%29.md)
  Initializes a newly allocated dictionary using the keys and values found in a file at a given path.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/nsdictionary/dictionarywithcontentsofurl:)*
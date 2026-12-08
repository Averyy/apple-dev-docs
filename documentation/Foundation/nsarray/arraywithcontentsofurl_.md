# arrayWithContentsOfURL:

**Framework**: Foundation  
**Kind**: method  
**Role**: Type Method

Creates and returns an array containing the contents specified by a given URL.

**Availability**:
- iOS 2.0+ - Deprecated in 27.3
- iPadOS 2.0+ - Deprecated in 27.3
- Mac Catalyst 13.1+ - Deprecated in 27.3
- macOS 10.0+ - Deprecated in 27.3
- tvOS 9.0+ - Deprecated in 27.3
- visionOS 1.0+ - Deprecated in 27.3
- watchOS 2.0+ - Deprecated in 27.3

## Declaration

```objc
+ (NSArray<id> *) arrayWithContentsOfURL:(NSURL *) url;
```

## Return Value

An array containing the contents specified by `aURL`. Returns `nil` if the location can’t be opened or if the contents of the location can’t be parsed into an array.

## Discussion

The array representation at the location identified by `aURL` must contain only property list objects (`NSString`, `NSData`, `NSArray`, or `NSDictionary` objects). The objects contained by this array are immutable, even if the array is mutable.

## Parameters

- `url`: The location of a file containing a string representation of an array produced by the [`write(to:atomically:)`](./write%28to,atomically%29.md) method.

## See Also

### Related Documentation
- [func write(to: URL, atomically: Bool) -> Bool](./write%28to,atomically%29.md)
  Writes the contents of the array to the location specified by a given URL.
### Creating an Array
- [+ array](./array.md)
  Creates and returns an empty array.
- [+ arrayWithArray:](./arraywitharray_.md)
  Creates and returns an array containing the objects in another given array.
- [+ arrayWithContentsOfFile:](./arraywithcontentsoffile_.md)
  Creates and returns an array containing the contents of the file specified by a given path.
- [convenience init(object: Any)](./init%28object%29.md)
  Creates and returns an array containing a given object.
- [+ arrayWithObjects:](./arraywithobjects_.md)
  Creates and returns an array containing the objects in the argument list.
- [convenience init(objects: UnsafePointer<AnyObject>, count: Int)](./init%28objects,count%29-7dct1.md)
  Creates and returns an array that includes a given number of objects from a given C array.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/nsarray/arraywithcontentsofurl:)*
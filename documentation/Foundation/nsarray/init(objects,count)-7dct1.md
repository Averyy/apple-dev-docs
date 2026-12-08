# init(objects:count:)

**Framework**: Foundation  
**Kind**: init  
**Role**: Initializer

Creates and returns an array that includes a given number of objects from a given C array.

**Availability**:
- iOS 2.0+
- iPadOS 2.0+
- Mac Catalyst 13.0+
- macOS 10.0+
- tvOS 9.0+
- visionOS 1.0+
- watchOS 2.0+

## Declaration

```swift
convenience init(objects: UnsafePointer<AnyObject>, count cnt: Int)
```

```objc
+ (instancetype) arrayWithObjects:(ObjectType const[]) objects count:(NSUInteger) cnt;
```

## Return Value

A new array including the first `count` objects from `objects`.

## Discussion

Elements are added to the new array in the same order they appear in `objects`, up to but not including index `count`. For example:

```objc
NSString *strings[3];
strings[0] = @"First";
strings[1] = @"Second";
strings[2] = @"Third";
 
NSArray *stringsArray = [NSArray arrayWithObjects:strings count:2];
// strings array contains { @"First", @"Second" }
```

## Parameters

- `objects`: A C array of objects.
- `cnt`: The number of values from the `objects` C array to include in the new array. This number will be the count of the new array—it must not be negative or greater than the number of elements in `objects`.

## See Also

### Creating an Array
- [convenience init(object: Any)](./init%28object%29.md)
  Creates and returns an array containing a given object.
- [+ array](./array.md)
  Creates and returns an empty array.
- [+ arrayWithArray:](./arraywitharray_.md)
  Creates and returns an array containing the objects in another given array.
- [+ arrayWithContentsOfFile:](./arraywithcontentsoffile_.md)
  Creates and returns an array containing the contents of the file specified by a given path.
- [+ arrayWithContentsOfURL:](./arraywithcontentsofurl_.md)
  Creates and returns an array containing the contents specified by a given URL.
- [+ arrayWithObjects:](./arraywithobjects_.md)
  Creates and returns an array containing the objects in the argument list.
### Related Documentation
- [- getObjects:range:](./getobjects_range_.md)
  Copies references to objects contained in the array that fall within the specified range to `aBuffer`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/nsarray/init(objects:count:)-7dct1)*
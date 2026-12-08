# init(contentsOf:options:)

**Framework**: Foundation  
**Kind**: init  
**Role**: Initializer

Creates a data object from the data at the provided file URL using specific reading options.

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
init(contentsOf url: URL, options readOptionsMask: NSData.ReadingOptions = []) throws
```

```objc
- (instancetype) initWithContentsOfURL:(NSURL *) url options:(NSDataReadingOptions) readOptionsMask error:(NSError **) errorPtr;
```

## Discussion

If the system can’t create an instance, the initializer may throw in Swift, or return `nil` in Objective-C.

> ❗ **Important**:  As this method runs synchronously and blocks the calling thread until it finishes, don’t invoke it from the main thread. Use file coordination or one of the nonblocking file-related APIs instead. For more information, see [Improving performance and stability when accessing the file system](../improving-performance-and-stability-when-accessing-the-file-system.md).

## Parameters

- `url`: The location on disk of the data to read.
- `readOptionsMask`: The mask specifying the options to use when reading the data. For more information, see [`NSData.ReadingOptions`](./readingoptions.md).

## See Also

### Reading Data from a File
- [init?(contentsOfFile: String)](./init%28contentsoffile%29.md)
  Initializes a data object with the content of the file at a given path.
- [init(contentsOfFile: String, options: NSData.ReadingOptions) throws](./init%28contentsoffile,options%29.md)
  Initializes a data object with the content of the file at a given path.
- [init?(contentsOf: URL)](./init%28contentsof%29.md)
  Creates a data object from the data at the specified file URL, or returns `nil` if the system can’t create one.
- [NSData.ReadingOptions](./readingoptions.md)
  Options for methods used to read data objects.
- [init?(contentsOfMappedFile: String)](./init%28contentsofmappedfile%29.md)
  Initializes a data object with the contents of the mapped file specified by a given path.
- [class func dataWithContentsOfMappedFile(String) -> Any?](./datawithcontentsofmappedfile%28_%29.md)
  Creates a data object from the mapped file at a given path.
- [+ dataWithContentsOfFile:](./datawithcontentsoffile_.md)
  Creates a data object by reading every byte from the file at a given path.
- [+ dataWithContentsOfFile:options:error:](./datawithcontentsoffile_options_error_.md)
  Creates a data object by reading every byte from the file at a given path.
- [+ dataWithContentsOfURL:](./datawithcontentsofurl_.md)
  Creates a data object from the data at the specified file URL.
- [+ dataWithContentsOfURL:options:error:](./datawithcontentsofurl_options_error_.md)
  Creates a data object from the data at the provided file URL using specific reading options.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/nsdata/init(contentsof:options:))*
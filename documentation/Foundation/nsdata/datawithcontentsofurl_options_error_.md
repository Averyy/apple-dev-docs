# dataWithContentsOfURL:options:error:

**Framework**: Foundation  
**Kind**: method  
**Role**: Type Method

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

```objc
+ (instancetype) dataWithContentsOfURL:(NSURL *) url options:(NSDataReadingOptions) readOptionsMask error:(NSError **) errorPtr;
```

## Return Value

A data object that contains the file’s data, or [`nil`](../../ObjectiveC/nil-227m0.md) if the system can’t create one.

## Discussion

> ❗ **Important**:  As this method runs synchronously and blocks the calling thread until it finishes, don’t invoke it from the main thread. Use file coordination or one of the nonblocking file-related APIs instead. For more information, see [Improving performance and stability when accessing the file system](../improving-performance-and-stability-when-accessing-the-file-system.md).

## Parameters

- `url`: The location on disk of the data to read.
- `readOptionsMask`: The mask specifying the options to use when reading the data. For more information, see [`NSData.ReadingOptions`](./readingoptions.md).
- `errorPtr`: [`nil`](../../ObjectiveC/nil-227m0.md) if the data is read; otherwise, an error object describing the failure.

## See Also

### Reading Data from a File
- [+ dataWithContentsOfFile:](./datawithcontentsoffile_.md)
  Creates a data object by reading every byte from the file at a given path.
- [+ dataWithContentsOfFile:options:error:](./datawithcontentsoffile_options_error_.md)
  Creates a data object by reading every byte from the file at a given path.
- [+ dataWithContentsOfURL:](./datawithcontentsofurl_.md)
  Creates a data object from the data at the specified file URL.
- [init?(contentsOfFile: String)](./init%28contentsoffile%29.md)
  Initializes a data object with the content of the file at a given path.
- [init(contentsOfFile: String, options: NSData.ReadingOptions) throws](./init%28contentsoffile,options%29.md)
  Initializes a data object with the content of the file at a given path.
- [init?(contentsOf: URL)](./init%28contentsof%29.md)
  Creates a data object from the data at the specified file URL, or returns `nil` if the system can’t create one.
- [init(contentsOf: URL, options: NSData.ReadingOptions) throws](./init%28contentsof,options%29.md)
  Creates a data object from the data at the provided file URL using specific reading options.
- [NSData.ReadingOptions](./readingoptions.md)
  Options for methods used to read data objects.
- [init?(contentsOfMappedFile: String)](./init%28contentsofmappedfile%29.md)
  Initializes a data object with the contents of the mapped file specified by a given path.
- [class func dataWithContentsOfMappedFile(String) -> Any?](./datawithcontentsofmappedfile%28_%29.md)
  Creates a data object from the mapped file at a given path.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/nsdata/datawithcontentsofurl:options:error:)*
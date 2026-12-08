# init(contentsOf:)

**Framework**: Foundation  
**Kind**: init  
**Role**: Initializer

Creates a data object from the data at the specified file URL, or returns `nil` if the system can’t create one.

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
init?(contentsOf url: URL)
```

```objc
- (instancetype) initWithContentsOfURL:(NSURL *) url;
```

## Discussion

> ❗ **Important**:  As this method runs synchronously and blocks the calling thread until it finishes, don’t invoke it from the main thread. Use file coordination or one of the nonblocking file-related APIs instead. For more information, see [Improving performance and stability when accessing the file system](../improving-performance-and-stability-when-accessing-the-file-system.md).

If you specify a malformed URL or the referenced location doesn’t exist on disk, the initializer fails and returns [`nil`](../../ObjectiveC/nil-227m0.md). To handle such errors, use [`init(contentsOf:options:)`](./init%28contentsof,options%29.md) instead.

## Parameters

- `url`: The location on disk of the data to read.

## See Also

### Reading Data from a File
- [init?(contentsOfFile: String)](./init%28contentsoffile%29.md)
  Initializes a data object with the content of the file at a given path.
- [init(contentsOfFile: String, options: NSData.ReadingOptions) throws](./init%28contentsoffile,options%29.md)
  Initializes a data object with the content of the file at a given path.
- [init(contentsOf: URL, options: NSData.ReadingOptions) throws](./init%28contentsof,options%29.md)
  Creates a data object from the data at the provided file URL using specific reading options.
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

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/nsdata/init(contentsof:))*
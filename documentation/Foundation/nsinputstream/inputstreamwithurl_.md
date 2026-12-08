# inputStreamWithURL:

**Framework**: Foundation  
**Kind**: method  
**Role**: Type Method

Creates and returns an initialized `NSInputStream` object that reads data from the file at a given URL.

**Availability**:
- iOS 4.0+
- iPadOS 4.0+
- Mac Catalyst 13.1+
- macOS 10.6+
- tvOS 9.0+
- visionOS 1.0+
- watchOS 2.0+

## Declaration

```objc
+ (instancetype) inputStreamWithURL:(NSURL *) url;
```

## Return Value

An initialized `NSInputStream` object that reads data from the URL at `url`.

## Discussion

The stream must be opened before it can be used.

## Parameters

- `url`: The URL to the file.

## See Also

### Creating Streams
- [+ inputStreamWithData:](./inputstreamwithdata_.md)
  Creates and returns an initialized `NSInputStream` object for reading from a given `NSData` object.
- [+ inputStreamWithFileAtPath:](./inputstreamwithfileatpath_.md)
  Creates and returns an initialized `NSInputStream` object that reads data from the file at a given path.
- [init(data: Data)](../inputstream/init%28data%29.md)
  Initializes and returns an `NSInputStream` object for reading from a given `NSData` object.
- [convenience init?(fileAtPath: String)](../inputstream/init%28fileatpath%29.md)
  Initializes and returns an `NSInputStream` object that reads data from the file at a given path.
- [init?(url: URL)](../inputstream/init%28url%29-1lfmj.md)
  Initializes and returns an `NSInputStream` object that reads data from the file at a given URL.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/nsinputstream/inputstreamwithurl:)*
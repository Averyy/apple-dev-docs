# GeneratedContent.ParsingError

**Framework**: Foundation Models  
**Kind**: struct  
**Role**: Structure

A failure that occurs when a string cannot be parsed into generated content.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+
- watchOS 27.0+

## Declaration

```swift
struct ParsingError
```

## Topics

### Creating an instance
- [init(rawContent: String, underlyingError: (any Error)?, debugDescription: String)](./parsingerror/init%28rawcontent,underlyingerror,debugdescription%29.md)
  Creates a parsing failure value.
### Inspecting the instance
- [var rawContent: String](./parsingerror/rawcontent.md)
  The raw content that could not be parsed.
- [var underlyingError: (any Error)?](./parsingerror/underlyingerror.md)
  The underlying error that caused the parsing failure, if any.
- [var debugDescription: String](./parsingerror/debugdescription.md)
  A debug description of what failed to parse.

## Relationships

### Conforms To
- [Copyable](../../Swift/copyable.md)
- [CustomDebugStringConvertible](../../Swift/customdebugstringconvertible.md)
- [Error](../../Swift/error.md)
- [Escapable](../../Swift/escapable.md)
- [LocalizedError](../../Foundation/localizederror.md)
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/generatedcontent/parsingerror)*
# CTLineGetBoundsWithOptions(_:_:)

**Framework**: Core Text  
**Kind**: func  
**Role**: Function

Calculates the bounds for a line.

**Availability**:
- iOS 6.0+
- iPadOS 6.0+
- Mac Catalyst 13.1+
- macOS 10.8+
- tvOS 9.0+
- visionOS 1.0+
- watchOS 2.0+

## Declaration

```swift
func CTLineGetBoundsWithOptions(_ line: CTLine, _ options: CTLineBoundsOptions) -> CGRect
```

```c
extern CGRect CTLineGetBoundsWithOptions(CTLineRef line, CTLineBoundsOptions options);
```

## Return Value

The bounds of the line as specified by the type and options, such that the coordinate origin is coincident with the line origin and the rect origin is at the bottom left. If the line is invalid, this function will return [`CGRectNull`](../CoreGraphics/cgrectnull.md).

## Parameters

- `line`: The line for which you calculate the bounds.
- `options`: Desired options or `0` if none.

## See Also

### Related Documentation
- [struct CTLineBoundsOptions](./ctlineboundsoptions.md)
  Options for getting the bounds of a line of text.
### Measuring Lines
- [func CTLineGetImageBounds(CTLine, CGContext?) -> CGRect](./ctlinegetimagebounds%28_,_%29.md)
  Calculates the image bounds for a line.
- [func CTLineGetTypographicBounds(CTLine, UnsafeMutablePointer<CGFloat>?, UnsafeMutablePointer<CGFloat>?, UnsafeMutablePointer<CGFloat>?) -> Double](./ctlinegettypographicbounds%28_,_,_,_%29.md)
  Calculates the typographic bounds of a line.
- [func CTLineGetTrailingWhitespaceWidth(CTLine) -> Double](./ctlinegettrailingwhitespacewidth%28_%29.md)
  Returns the trailing whitespace width for a line.


---

*[View on Apple Developer](https://developer.apple.com/documentation/coretext/ctlinegetboundswithoptions(_:_:))*
# init(from:)

**Framework**: Immersive Media Support  
**Kind**: init  
**Role**: Initializer

Creates a `FadeEnvironmentCommand` instance from the specified decoder.

**Availability**:
- iOS 26.4+
- iPadOS 26.4+
- Mac Catalyst 26.4+
- macOS 26.0+
- visionOS 26.0+

## Declaration

```swift
init(from decoder: any Decoder) throws
```

## Parameters

- `decoder`: The decoder that contains a command to parse.

## See Also

### Initializers
- [init(id: Int, time: CMTime, duration: CMTime, direction: FadeEnvironmentCommand.FadeDirection, opacity: Float, offset: CMTime?)](./init%28id,time,duration,direction,opacity,offset%29.md)
  Creates a fade environment command instance.


---

*[View on Apple Developer](https://developer.apple.com/documentation/immersivemediasupport/fadeenvironmentcommand/init(from:))*
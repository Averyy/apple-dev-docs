# invalidate()

**Framework**: AudioAccessoryKit  
**Kind**: method  
**Role**: Instance Method  
**Required**: Yes

Notifies the handler when the head-tracking session ends.

**Availability**:
- iOS 27.0+

## Declaration

```swift
func invalidate()
```

## Discussion

The system calls this method when the session ends. Release the session associated to the original [`activate(for:)`](./activate%28for%29.md) call; after the invocation of this method, the handler no longer receives state or forwards sensor data.

## See Also

### Handling the session life cycle
- [func activate(for: AudioAccessoryHeadTracking.Session)](./activate%28for%29.md)
  Notifies the handler that a head-tracking session starts.


---

*[View on Apple Developer](https://developer.apple.com/documentation/audioaccessorykit/audioaccessoryheadtracking/handler/invalidate())*
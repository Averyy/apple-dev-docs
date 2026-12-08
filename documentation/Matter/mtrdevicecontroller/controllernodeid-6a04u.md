# controllerNodeID

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

Return the Node ID assigned to the controller.  Will return nil if the controller is not running (and hence does not know its node id).

**Availability**:
- iOS 16.4+
- iPadOS 16.4+
- Mac Catalyst 16.4+
- macOS 13.3+
- tvOS 16.4+
- visionOS 1.0+
- watchOS 9.4+

## Declaration

```swift
var controllerNodeID: NSNumber? { get }
```

```objc
@property (nonatomic, readonly, nullable) NSNumber * controllerNodeID;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontroller/controllernodeid-6a04u)*
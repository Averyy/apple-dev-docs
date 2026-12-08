# handleReport(withController:nodeId:values:error:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method  
**Required**: Yes

Handles a report received by a device controller

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.1+
- macOS 13.0+
- tvOS 16.0+
- visionOS 1.0+
- watchOS 9.0+

## Declaration

```swift
func handleReport(withController controller: Any?, nodeId: UInt64, values: Any?, error: (any Error)?)
```

```objc
- (void) handleReportWithController:(id) controller nodeId:(uint64_t) nodeId values:(id) values error:(NSError *) error;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerclientprotocol/handlereport(withcontroller:nodeid:values:error:))*
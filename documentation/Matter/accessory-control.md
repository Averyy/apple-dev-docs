# Accessory control

**Framework**: Matter  
**Role**: API Collection

Communicate with commissioned Matter accessories.

## Overview

Once you’ve commissioned a Matter accessory, use these methods to read and write data, subscribe to data updates, and send commands.

## Topics

### Controlling accessories
- [class MTRAttributeRequestPath](./mtrattributerequestpath.md)
- [class MTREventRequestPath](./mtreventrequestpath.md)
- [class MTRProductIdentity](./mtrproductidentity.md)
- [class MTRDevice](./mtrdevice.md)
- [class MTRBaseDevice](./mtrbasedevice.md)
- [class MTRClusterStateCacheContainer](./mtrclusterstatecachecontainer.md)
- [class MTRWriteParams](./mtrwriteparams.md)
  An object that controls the behavior of cluster writes.
- [class MTRReadParams](./mtrreadparams.md)
  An object that controls the behavior of attribute and event reads and subscriptions.
- [class MTRSubscribeParams](./mtrsubscribeparams.md)
  An object that controls the behavior of attribute and event subscriptions.
- [class MTRClusterPath](./mtrclusterpath.md)
- [class MTRAttributePath](./mtrattributepath.md)
- [class MTREventPath](./mtreventpath.md)
- [class MTRCommandPath](./mtrcommandpath.md)
- [class MTRAttributeReport](./mtrattributereport.md)
- [class MTREventReport](./mtreventreport.md)
- [protocol MTRDeviceDelegate](./mtrdevicedelegate.md)
- [protocol MTRDeviceControllerClientProtocol](./mtrdevicecontrollerclientprotocol.md)
- [protocol MTRDeviceControllerServerProtocol](./mtrdevicecontrollerserverprotocol.md)
- [class MTRAsyncCallbackQueueWorkItem](./mtrasynccallbackqueueworkitem.md)
- [class MTRAsyncCallbackWorkQueue](./mtrasynccallbackworkqueue.md)
- [class MTRAttributeCacheContainer](./mtrattributecachecontainer.md)
- [class MTROTAHeaderParser](./mtrotaheaderparser.md)
### Logging information
- [typealias MTRLogCallback](./mtrlogcallback.md)
  A handler that the Matter framework calls to deliver a log message, along with its log type and module name.
- [func MTRSetLogCallback(MTRLogType, MTRLogCallback?)](./mtrsetlogcallback%28_,_%29.md)
  Sets a handler that receives log messages from the Matter stack.
### Handling errors
- [typealias MTRDeviceErrorHandler](./mtrdeviceerrorhandler.md)
  A handler that receives the error that terminates a subscription to a device.
- [struct MTRError](./mtrerror.md)
- [MTRError.Code](./mtrerror/code.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/accessory-control)*
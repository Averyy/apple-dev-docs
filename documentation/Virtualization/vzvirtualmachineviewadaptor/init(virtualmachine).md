# init(virtualMachine:)

**Framework**: Virtualization  
**Kind**: init  
**Role**: Initializer

Initializes a new virtual machine view adaptor with the specified virtual machine object.

**Availability**:
- macOS 27.0+

## Declaration

```swift
init(virtualMachine: VZVirtualMachine)
```

## Discussion

If the virtual machine (VM) has graphics devices, the framework uses the first display device. If the VM has no graphics devices, the framework creates the adaptor but the view won’t have a display.


---

*[View on Apple Developer](https://developer.apple.com/documentation/virtualization/vzvirtualmachineviewadaptor/init(virtualmachine:))*
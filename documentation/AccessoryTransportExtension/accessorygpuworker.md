# AccessoryGPUWorker

**Framework**: Accessory Transport Extension  
**Kind**: struct  
**Role**: Structure

A feature for GPU work that carries data between your data provider and transport extensions.

**Availability**:
- iOS 27.3+

## Declaration

```swift
struct AccessoryGPUWorker
```

## Mentions

- [Sending data to an accessory in the background](./sending-data-to-an-accessory-in-the-background.md)

## Overview

An *accessory GPU worker* exchanges information in the background like [`AccessoryWorker`](./accessoryworker.md) does, but runs under a more permissive sandbox profile that permits GPU access. Create an instance of this structure in the `extensionPoint` of your [`AccessoryDataProvider`](./accessorydataprovider.md) extension, and open sessions from your transport extension with [`makeFeatureSession(_:)`](./accessorytransportsession/makefeaturesession%28_%29.md) in response to events from your accessory. Your app defines the data format, and the Accessory Transport Extension framework treats the data as opaque, with no additional encryption. Enroll the feature for each accessory with [`requestAuthorization(for:)`](./accessorygpuworker/requestauthorization%28for%29.md). For more information, see [Sending data to an accessory in the background](./sending-data-to-an-accessory-in-the-background.md).

> ❗ **Important**: Don’t use `AccessoryGPUWorker` for tasks unrelated to servicing your app’s connected accessory.

## Perform GPU work in the background

To perform work that requires the GPU in the background, you can use [Metal](../Metal/Metal.md), [Metal Performance Shaders](../MetalPerformanceShaders/MetalPerformanceShaders.md), [Core ML](../CoreML/CoreML.md) inference on the GPU or Neural Engine, and direct GPU memory access through Metal buffers ([`MTLBuffer`](../Metal/mtlbuffer.md)).

## Run GPU tasks within runtime limits

GPU worker tasks use more battery than regular worker tasks, so use a GPU worker task only when your accessory needs GPU processing. For example, your extension can process an image that your accessory sends, or load a lightweight Core ML model to run inference on sensor data and then send the result back.

Each GPU worker task is one feature session, which starts when your extension activates the session and ends when the session invalidates. Your app can run up to six GPU worker tasks for each accessory in any 30-minute period, and the system stops each task after three minutes. Your extension can start a new task at any time. When your app has already used its six tasks for an accessory, the system defers the new task and starts it when the allowance permits. Save your progress while the task runs, and split longer jobs, such as processing a large batch of images that your accessory sends, across more than one task. Stop each task as soon as its work finishes to protect the device’s resources and battery life.

The system applies the limits to each app separately. When another app shares your accessory, the system gives that app’s extension its own allowance of GPU worker tasks for the accessory. When system constraints can’t support a task, the system defers it to a later time.

The activation succeeds when the system starts or defers a task, without notifying your extension if there’s a delay. The system calls [`sessionStarted(_:)`](./accessoryfeatureruntimesessionhandler/sessionstarted%28_%29.md) only when the session starts, so your extension needs to handle a task that doesn’t run immediately after [`activate()`](./accessoryfeatureruntimesession/activate%28%29.md). When the system rejects a task during activation, or when a task reaches its three-minute limit, the system calls [`sessionInvalidated(error:)`](./accessoryfeatureruntimesessionhandler/sessioninvalidated%28error%29.md) with [`AccessoryTransportSession.Error.unavailable`](./accessorytransportsession/error/unavailable.md). Track the elapsed time in your extension so the task can finish before the system stops it at three minutes.

Background work has a lower priority than foreground work; the system runs GPU worker tasks at a background quality-of-service (QoS) level instead of real-time priority. The system applies memory and thermal constraints to GPU worker tasks, so it can pause or stop a task when the device is under pressure. Build your extension to tolerate interruptions.

## Topics

### Handling data-provider sessions
- [AccessoryGPUWorker.Handler](./accessorygpuworker/handler.md)
  A handler type for the session’s data provider.
- [AccessoryGPUWorker.Session](./accessorygpuworker/session.md)
  A class that represents the data provider within a session.
### Handling transport-extension sessions
- [AccessoryGPUWorker.FeatureSession](./accessorygpuworker/featuresession.md)
  A class that represents the session’s transport extension.
### Checking authorization
- [static func authorizationStatus(for: ASAccessory) async throws -> AccessoryFeatureAuthorizationStatus](./accessorygpuworker/authorizationstatus%28for%29.md)
  Returns the feature’s current authorization status for an accessory.
- [static func requestAuthorization(for: ASAccessory) async throws -> AccessoryFeatureAuthorizationStatus](./accessorygpuworker/requestauthorization%28for%29.md)
  Enrolls the feature for an accessory.
- [enum AccessoryFeatureAuthorizationStatus](./accessoryfeatureauthorizationstatus.md)
  A status that describes whether the system authorizes a feature for an accessory.
### Creating the feature
- [init(() -> any AccessoryFeatureSessionHandler<AccessoryGPUWorker.Session>)](./accessorygpuworker/init%28_%29.md)
  Initializes a GPU worker feature with a handler factory.

## Relationships

### Conforms To
- [AccessoryFeature](./accessoryfeature.md)
- [AppExtensionPoint.Capability](../ExtensionFoundation/appextensionpoint/capability.md)
- [Identifiable](../Swift/identifiable.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Background work
- [Sending data to an accessory in the background](./sending-data-to-an-accessory-in-the-background.md)
  Move data between your accessory and your app when a person’s device is asleep or your app is in the background.
- [struct AccessoryWorker](./accessoryworker.md)
  A feature that carries data between your data provider and transport extensions.


---

*[View on Apple Developer](https://developer.apple.com/documentation/accessorytransportextension/accessorygpuworker)*
# OS_ar_data_provider

**Framework**: ARKit  
**Kind**: protocol  
**Role**: Protocol

A source of live data from ARKit.

**Availability**:
- macOS
- visionOS

## Declaration

```swift
protocol OS_ar_data_provider : NSObjectProtocol
```

```objc
@protocol OS_ar_data_provider <NSObject>
```

## Relationships

### Inherits From
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)
### Inherited By
- [OS_ar_accessory_tracking_provider](./os_ar_accessory_tracking_provider.md)
- [OS_ar_barcode_detection_provider](./os_ar_barcode_detection_provider.md)
- [OS_ar_camera_frame_provider](./os_ar_camera_frame_provider.md)
- [OS_ar_camera_region_provider](./os_ar_camera_region_provider.md)
- [OS_ar_environment_light_estimation_provider](./os_ar_environment_light_estimation_provider.md)
- [OS_ar_hand_tracking_provider](./os_ar_hand_tracking_provider.md)
- [OS_ar_image_tracking_provider](./os_ar_image_tracking_provider.md)
- [OS_ar_object_tracking_provider](./os_ar_object_tracking_provider.md)
- [OS_ar_plane_detection_provider](./os_ar_plane_detection_provider.md)
- [OS_ar_room_tracking_provider](./os_ar_room_tracking_provider.md)
- [OS_ar_scene_reconstruction_provider](./os_ar_scene_reconstruction_provider.md)
- [OS_ar_shared_coordinate_space_provider](./os_ar_shared_coordinate_space_provider.md)
- [OS_ar_stereo_properties_provider](./os_ar_stereo_properties_provider.md)
- [OS_ar_visual_fidelity_provider](./os_ar_visual_fidelity_provider.md)
- [OS_ar_world_tracking_provider](./os_ar_world_tracking_provider.md)

## See Also

### Objective-C compatibility types
- [protocol OS_ar_anchor](./os_ar_anchor.md)
  The identity, location, and orientation of an object in world space.
- [protocol OS_ar_trackable_anchor](./os_ar_trackable_anchor.md)
  An anchor that can gain and lose its tracking state over the course of a session.
- [protocol OS_ar_authorization_result](./os_ar_authorization_result.md)
  Result of an authorization request.
- [protocol OS_ar_authorization_results](./os_ar_authorization_results.md)
  A collection of authorization results.
- [protocol OS_ar_device_anchor](./os_ar_device_anchor.md)
  An anchor representing the device’s position and orientation.
- [protocol OS_ar_error](./os_ar_error.md)
  An error reported by ARKit.
- [protocol OS_ar_data_providers](./os_ar_data_providers.md)
  A collection of data providers.
- [protocol OS_ar_geometry_element](./os_ar_geometry_element.md)
  A container for vertex indices of lines or triangles.
- [protocol OS_ar_geometry_source](./os_ar_geometry_source.md)
  A container for geometrical vector data.
- [protocol OS_ar_hand_anchor](./os_ar_hand_anchor.md)
  A hand’s position in a person’s surroundings.
- [protocol OS_ar_hand_skeleton](./os_ar_hand_skeleton.md)
  Represents a hand skeleton with joints and their transforms.
- [protocol OS_ar_hand_tracking_provider](./os_ar_hand_tracking_provider.md)
  A source of live data about the position of a person’s hands and hand joints.
- [protocol OS_ar_hand_tracking_configuration](./os_ar_hand_tracking_configuration.md)
  Configuration for hand tracking.
- [protocol OS_ar_image_tracking_configuration](./os_ar_image_tracking_configuration.md)
  Configuration for image tracking.
- [protocol OS_ar_plane_detection_configuration](./os_ar_plane_detection_configuration.md)
  Configuration for plane detection.


---

*[View on Apple Developer](https://developer.apple.com/documentation/arkit/os_ar_data_provider)*
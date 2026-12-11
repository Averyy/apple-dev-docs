# ar_device_anchor_tracking_state_t

**Framework**: ARKit  
**Kind**: enum  
**Role**: Enumeration

Values that describe the tracking states of a device anchor.

**Availability**:
- macOS
- visionOS

## Declaration

```c
typedef enum { ... } ar_device_anchor_tracking_state_t;
```

## Topics

### Tracking states
- [ar_device_anchor_tracking_state_orientation_tracked](./ar_device_anchor_tracking_state_t/ar_device_anchor_tracking_state_orientation_tracked.md)
  The value that indicates that the framework is only currently tracking orientation.
- [ar_device_anchor_tracking_state_tracked](./ar_device_anchor_tracking_state_t/ar_device_anchor_tracking_state_tracked.md)
  The value that indicates that the framework is currently tracking both position and orientation.
- [ar_device_anchor_tracking_state_untracked](./ar_device_anchor_tracking_state_t/ar_device_anchor_tracking_state_untracked.md)
  The value that indicates the framework isn’t tracking the anchor.

## See Also

### World tracking
- [ar_world_anchor_create_with_origin_from_anchor_transform](./ar_world_anchor_create_with_origin_from_anchor_transform.md)
  Creates a world anchor from a position and orientation in world space.
- [ar_world_anchor_is_shared_with_nearby_participants](./ar_world_anchor_is_shared_with_nearby_participants.md)
  Check if a world anchor is marked to be shared with nearby participants.
- [ar_world_anchor_shared_with_nearby_participants_create](./ar_world_anchor_shared_with_nearby_participants_create.md)
  Initialize a world anchor that should be shared with nearby participants.
- [ar_world_anchor_sharing_availability_update_handler_function_t](./ar_world_anchor_sharing_availability_update_handler_function_t.md)
  Function pointer called when there is a change in world anchor sharing availability.
- [ar_world_anchor_sharing_availability_update_handler_t](./ar_world_anchor_sharing_availability_update_handler_t.md)
  A handler that the provider calls when there is a change in world anchor sharing availability.
- [ar_world_tracking_add_anchor_completion_handler_t](./ar_world_tracking_add_anchor_completion_handler_t.md)
  A handler to call upon completion of a request to add a world anchor.
- [ar_world_tracking_remove_anchor_completion_handler_t](./ar_world_tracking_remove_anchor_completion_handler_t.md)
  A handler to call upon completion of a request to remove a world anchor.
- [ar_world_tracking_remove_all_anchors_completion_handler_function_t](./ar_world_tracking_remove_all_anchors_completion_handler_function_t.md)
  Function called when a request to remove all known world anchors has completed (successfully or not).
- [ar_world_tracking_remove_all_anchors_completion_handler_t](./ar_world_tracking_remove_all_anchors_completion_handler_t.md)
  Function called when a request to remove all known world anchors has completed (successfully or not).
- [ar_world_tracking_anchor_update_handler_t](./ar_world_tracking_anchor_update_handler_t.md)
  A handler for receiving updates to world anchors.
- [ar_world_tracking_configuration_create](./ar_world_tracking_configuration_create.md)
  Creates a world tracking configuration.
- [ar_world_anchors_enumerate_anchors](./ar_world_anchors_enumerate_anchors.md)
  Enumerates a collection of world anchors.
- [ar_world_anchors_enumerate_anchors_f](./ar_world_anchors_enumerate_anchors_f.md)
  Enumerates a collection of world anchors using a function.
- [ar_world_anchors_get_count](./ar_world_anchors_get_count.md)
  Gets the number of world anchors in the collection.
- [ar_world_tracking_provider_create](./ar_world_tracking_provider_create.md)
  Creates a world tracking provider.


---

*[View on Apple Developer](https://developer.apple.com/documentation/arkit/ar_device_anchor_tracking_state_t)*
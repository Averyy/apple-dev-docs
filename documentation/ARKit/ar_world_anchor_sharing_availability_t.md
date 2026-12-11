# ar_world_anchor_sharing_availability_t

**Framework**: ARKit  
**Kind**: enum  
**Role**: Enumeration

Enumeration indicating the availability of world anchor sharing.

**Availability**:
- macOS
- visionOS

## Declaration

```c
typedef enum { ... } ar_world_anchor_sharing_availability_t;
```

## Topics

### Enumeration Cases
- [ar_world_anchor_sharing_availability_available](./ar_world_anchor_sharing_availability_t/ar_world_anchor_sharing_availability_available.md)
  Enumeration indicating the availability of world anchor sharing.
- [ar_world_anchor_sharing_availability_unavailable](./ar_world_anchor_sharing_availability_t/ar_world_anchor_sharing_availability_unavailable.md)
  Enumeration indicating the availability of world anchor sharing.

## See Also

### Anchors
- [ar_anchor_get_identifier](./ar_anchor_get_identifier.md)
  Gets the unique identifier that distinguishes this anchor from all other anchors.
- [ar_anchor_get_timestamp](./ar_anchor_get_timestamp.md)
  Gets the timestamp corresponding to the anchor.
- [ar_anchor_get_origin_from_anchor_transform](./ar_anchor_get_origin_from_anchor_transform.md)
  Gets the transform from the anchor to the origin coordinate system.
- [ar_trackable_anchor_is_tracked](./ar_trackable_anchor_is_tracked.md)
  Returns a Boolean value that indicates whether ARKit is tracking an anchor.
- [ar_anchor_t](./ar_anchor_t.md)
  The identity, location, and orientation of an object in world space.
- [ar_mesh_anchor_t](./ar_mesh_anchor_t.md)
  An anchor that represents a reconstructed mesh from the physical environment.
- [ar_mesh_anchors_t](./ar_mesh_anchors_t.md)
  A collection of mesh anchors.
- [ar_mesh_anchors_enumerator_t](./ar_mesh_anchors_enumerator_t.md)
  A handler for enumerating a collection of mesh anchors.
- [ar_image_anchor_t](./ar_image_anchor_t.md)
  A 2D image’s position in a person’s surroundings.
- [ar_image_anchors_t](./ar_image_anchors_t.md)
  A collection of image anchors.
- [ar_image_anchors_enumerator_t](./ar_image_anchors_enumerator_t.md)
  A handler for enumerating a collection of image anchors.
- [ar_hand_anchor_t](./ar_hand_anchor_t.md)
  A hand’s position in a person’s surroundings.
- [ar_trackable_anchor_t](./ar_trackable_anchor_t.md)
  An anchor that can gain and lose its tracking state over the course of a session.
- [ar_world_anchor_t](./ar_world_anchor_t.md)
  A fixed location in a person’s surroundings.
- [ar_world_anchors_t](./ar_world_anchors_t.md)
  A collection of world anchors.


---

*[View on Apple Developer](https://developer.apple.com/documentation/arkit/ar_world_anchor_sharing_availability_t)*
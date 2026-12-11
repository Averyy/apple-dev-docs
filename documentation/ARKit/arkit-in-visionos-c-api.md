# ARKit in visionOS C API

**Framework**: ARKit  
**Role**: API Collection

Integrate ARKit with low-level libraries and functionality.

## Overview

ARKit in visionOS includes a full C API for compatibility with C and Objective-C apps and frameworks.

## Topics

### Sessions
- [ar_session_t](./ar_session_t.md)
  The main entry point for receiving data from ARKit.
- [ar_session_create](./ar_session_create.md)
  Creates a new session.
- [ar_session_create_with_device](./ar_session_create_with_device.md)
  Create a session connected to the specified device.
- [ar_session_query_authorization_results](./ar_session_query_authorization_results.md)
  Checks whether the current session is authorized for particular authorization types without requesting authorization.
- [ar_session_query_authorization_results_f](./ar_session_query_authorization_results_f.md)
  Checks whether the current session is authorized for particular authorization types without requesting authorization.
- [ar_session_request_authorization](./ar_session_request_authorization.md)
  Requests authorization from the user to use the specified kinds of ARKit data.
- [ar_session_request_authorization_f](./ar_session_request_authorization_f.md)
  Requests authorization from the user to use the specified kinds of ARKit data.
- [ar_session_run](./ar_session_run.md)
  Runs a session with the data providers you supply.
- [ar_session_set_authorization_update_handler](./ar_session_set_authorization_update_handler.md)
  Sets the handler for receiving updates in authorization status for a specific authorization type.
- [ar_session_set_authorization_update_handler_f](./ar_session_set_authorization_update_handler_f.md)
  Sets the handler for receiving updates in authorization status for a specific authorization type.
- [ar_session_copy_data_providers](./ar_session_copy_data_providers.md)
  Get a copy of the collection of all data providers on this session.
- [ar_session_set_data_provider_state_change_handler](./ar_session_set_data_provider_state_change_handler.md)
  Sets the handler for responding to a state change of one or more data providers.
- [ar_session_set_data_provider_state_change_handler_f](./ar_session_set_data_provider_state_change_handler_f.md)
  Sets the handler function for responding to a state change of one or more data providers.
- [ar_session_data_provider_state_change_handler_t](./ar_session_data_provider_state_change_handler_t.md)
  A handler that the session calls when one or more data providers associated with it change state.
- [ar_session_stop](./ar_session_stop.md)
  Stops a session.
- [typealias ar_device_t](./ar_device_t.md)
  Represents a physical device that a session can be run on.
### Memory Management
- [ar_release](./ar_release-c.func.md)
  Releases a reference count on an ARKit object.
- [ar_retain](./ar_retain-c.func.md)
  Adds a reference count to an ARKit object.
### Authorization
- [ar_authorization_status_t](./ar_authorization_status_t.md)
  The authorization states for a type of ARKit data.
- [ar_authorization_type_t](./ar_authorization_type_t.md)
  The authorization types you can request from ARKit.
- [ar_authorization_result_get_authorization_type](./ar_authorization_result_get_authorization_type.md)
  Gets the authorization type associated with an authorization result.
- [ar_authorization_result_get_status](./ar_authorization_result_get_status.md)
  Gets the authorization status associated with an authorization result.
- [ar_authorization_results_enumerate_results](./ar_authorization_results_enumerate_results.md)
  Enumerates a collection of authorization results.
- [ar_authorization_results_enumerate_results_f](./ar_authorization_results_enumerate_results_f.md)
  Enumerates a collection of authorization results using a function.
- [ar_authorization_results_get_count](./ar_authorization_results_get_count.md)
  Gets the number of authorization results in a collection.
- [ar_authorization_status_allowed](./ar_authorization_status_t/ar_authorization_status_allowed.md)
  Your app has permission to use the associated kind of ARKit data.
- [ar_authorization_status_denied](./ar_authorization_status_t/ar_authorization_status_denied.md)
  Your app doesn’t have permission to use the associated kind of ARKit data.
- [ar_authorization_status_not_determined](./ar_authorization_status_t/ar_authorization_status_not_determined.md)
  Permission for your app to use the associated kind of ARKit data is undetermined.
- [ar_authorization_result_t](./ar_authorization_result_t.md)
  Result of an authorization request.
- [ar_authorization_results_enumerator_t](./ar_authorization_results_enumerator_t.md)
  A handler for enumerating a collection of authorization results.
- [ar_authorization_results_handler_t](./ar_authorization_results_handler_t.md)
  A handler to call upon completion of an authorization request.
- [ar_authorization_results_t](./ar_authorization_results_t.md)
  A collection of authorization results.
- [ar_authorization_update_handler_t](./ar_authorization_update_handler_t.md)
  A handler for receiving updates in authorization status for a specific authorization type.
- [ar_authorization_results_handler_function_t](./ar_authorization_results_handler_function_t.md)
  Function to be called upon completion of an authorization request.
- [ar_authorization_update_handler_function_t](./ar_authorization_update_handler_function_t.md)
  Function to be called when there are updates to authorization.
- [ar_authorization_results_enumerator_function_t](./ar_authorization_results_enumerator_function_t.md)
  Function for enumerating a collection of authorization results.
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
- [ar_world_anchors_enumerator_t](./ar_world_anchors_enumerator_t.md)
  A handler for enumerating a collection of world anchors.
- [ar_world_anchor_sharing_availability_t](./ar_world_anchor_sharing_availability_t.md)
  Enumeration indicating the availability of world anchor sharing.
- [ar_plane_anchor_t](./ar_plane_anchor_t.md)
  An anchor that represents horizontal and vertical planes.
- [ar_plane_anchors_t](./ar_plane_anchors_t.md)
  A collection of plane anchors.
- [ar_plane_anchors_enumerator_t](./ar_plane_anchors_enumerator_t.md)
  A handler for enumerating a collection of plane anchors.
- [ar_plane_detection_provider_t](./ar_plane_detection_provider_t.md)
  A source of live data about planes in a person’s surroundings.
- [ar_hand_skeleton_joint_name_t](./ar_hand_skeleton_joint_name_t.md)
  Joint names in the hand skeleton.
- [ar_hand_anchor_query_status_t](./ar_hand_anchor_query_status_t.md)
  An enumeration that describes the status of a hand anchor query.
### Data providers
- [ar_data_provider_state_t](./ar_data_provider_state_t.md)
  The possible states of a data provider.
- [ar_data_provider_get_required_authorization_type](./ar_data_provider_get_required_authorization_type.md)
  The kinds of authorization you need to use a particular data provider type.
- [ar_data_provider_get_state](./ar_data_provider_get_state.md)
  Gets the current status of data coming from a data provider.
- [ar_data_providers_enumerator_t](./ar_data_providers_enumerator_t.md)
  A handler for enumerating a collection of data providers.
- [ar_data_providers_t](./ar_data_providers_t.md)
  A collection of data providers.
- [ar_data_providers_add_data_provider](./ar_data_providers_add_data_provider.md)
  Adds a data provider to a collection.
- [ar_data_providers_add_data_providers](./ar_data_providers_add_data_providers.md)
  Adds multiple data providers to a collection.
- [ar_data_providers_create](./ar_data_providers_create.md)
  Creates an empty collection of data providers.
- [ar_data_providers_create_with_data_providers](./ar_data_providers_create_with_data_providers.md)
  Creates a collection of data providers that contains the data providers you supply.
- [ar_data_providers_enumerate_data_providers_f](./ar_data_providers_enumerate_data_providers_f.md)
  Enumerates a collection of data providers using a function.
- [ar_data_providers_get_count](./ar_data_providers_get_count.md)
  Gets the number of data providers in a collection.
- [ar_data_providers_enumerate_data_providers](./ar_data_providers_enumerate_data_providers.md)
  Enumerates a collection of data providers.
- [ar_data_providers_remove_data_provider](./ar_data_providers_remove_data_provider.md)
  Removes a data provider from a collection.
- [ar_data_providers_remove_data_providers](./ar_data_providers_remove_data_providers.md)
  Removes multiple data providers from a collection.
- [ar_data_providers_enumerator_function_t](./ar_data_providers_enumerator_function_t.md)
  Function for enumerating a collection of data providers.
- [ar_session_data_provider_state_change_handler_function_t](./ar_session_data_provider_state_change_handler_function_t.md)
  A handler function that the session calls when one or more data providers associated with it change state.
- [ar_data_provider_t](./ar_data_provider_t.md)
  A source of live data from ARKit.
### Geometry
- [ar_geometry_primitive_type_t](./ar_geometry_primitive_type_t.md)
  The kinds of geometry primitives that a geometry element can contain.
- [ar_geometry_element_get_buffer](./ar_geometry_element_get_buffer.md)
  Gets a Metal buffer that contains index data that defines the geometry of an object.
- [ar_geometry_element_get_bytes_per_index](./ar_geometry_element_get_bytes_per_index.md)
  Gets the number of bytes that represent an index value.
- [ar_geometry_element_get_count](./ar_geometry_element_get_count.md)
  Gets the number of primitives in the Metal buffer for a geometry element.
- [ar_geometry_element_get_index_count_per_primitive](./ar_geometry_element_get_index_count_per_primitive.md)
  Gets the number of indices for each primitive.
- [ar_geometry_element_get_primitive_type](./ar_geometry_element_get_primitive_type.md)
  Gets the kind of primitive, lines or triangles, that a geometry element contains.
- [ar_geometry_source_get_buffer](./ar_geometry_source_get_buffer.md)
  Gets a Metal buffer that contains per-vector data for a geometry source.
- [ar_geometry_source_get_components_per_vector](./ar_geometry_source_get_components_per_vector.md)
  Gets the number of scalar components in each vector in a geometry source.
- [ar_geometry_source_get_count](./ar_geometry_source_get_count.md)
  Gets the number of vectors in a geometry source.
- [ar_geometry_source_get_format](./ar_geometry_source_get_format.md)
  Gets the vertex format for data in a geometry source’s buffer.
- [ar_geometry_source_get_offset](./ar_geometry_source_get_offset.md)
  Gets the offset, in bytes, from the beginning of a geometry source’s buffer.
- [ar_geometry_source_get_stride](./ar_geometry_source_get_stride.md)
  Gets the number of bytes between one vector and another in a geometry source’s buffer.
- [ar_geometry_primitive_type_line](./ar_geometry_primitive_type_t/ar_geometry_primitive_type_line.md)
  Two vertices that connect to form a line.
- [ar_geometry_primitive_type_triangle](./ar_geometry_primitive_type_t/ar_geometry_primitive_type_triangle.md)
  Three vertices that connect to form a triangle.
- [ar_geometry_element_t](./ar_geometry_element_t.md)
  A container for vertex indices of lines or triangles.
- [ar_geometry_source_t](./ar_geometry_source_t.md)
  A container for geometrical vector data.
- [ar_mesh_geometry_t](./ar_mesh_geometry_t.md)
  The shapes that make up a mesh anchor.
- [ar_mesh_anchors_enumerator_function_t](./ar_mesh_anchors_enumerator_function_t.md)
  Function for enumerating a collection of mesh anchors.
### Plane detection
- [ar_plane_alignment_t](./ar_plane_alignment_t.md)
  Option set describing possible orientation alignments of a detected plane.
- [ar_plane_classification_t](./ar_plane_classification_t.md)
  The kinds of object classification a plane anchor can have.
- [ar_plane_classification_ceiling](./ar_plane_classification_t/ar_plane_classification_ceiling.md)
  A ceiling.
- [ar_plane_classification_door](./ar_plane_classification_t/ar_plane_classification_door.md)
  A door.
- [ar_plane_classification_floor](./ar_plane_classification_t/ar_plane_classification_floor.md)
  A floor.
- [ar_plane_classification_seat](./ar_plane_classification_t/ar_plane_classification_seat.md)
  A seat.
- [ar_plane_classification_status_not_available](./ar_plane_classification_t/ar_plane_classification_status_not_available.md)
  A plane classification is currently unavailable.
- [ar_plane_classification_status_undetermined](./ar_plane_classification_t/ar_plane_classification_status_undetermined.md)
  A plane classification is undetermined.
- [ar_plane_classification_status_unknown](./ar_plane_classification_t/ar_plane_classification_status_unknown.md)
  A plane classification isn’t one of the known classes.
- [ar_plane_classification_table](./ar_plane_classification_t/ar_plane_classification_table.md)
  A table.
- [ar_plane_classification_wall](./ar_plane_classification_t/ar_plane_classification_wall.md)
  A wall.
- [ar_plane_classification_window](./ar_plane_classification_t/ar_plane_classification_window.md)
  A window.
- [ar_plane_anchor_get_alignment](./ar_plane_anchor_get_alignment.md)
  Gets the alignment — horizontal or vertical — of a plane anchor relative to gravity.
- [ar_plane_anchor_get_geometry](./ar_plane_anchor_get_geometry.md)
  Gets the geometry of a plane anchor.
- [ar_plane_anchor_get_plane_classification](./ar_plane_anchor_get_plane_classification.md)
  Gets the kind of real-world object that ARKit determines the plane anchor might be.
- [ar_plane_anchors_enumerate_anchors](./ar_plane_anchors_enumerate_anchors.md)
  Enumerates a collection of plane anchors.
- [ar_plane_anchors_enumerate_anchors_f](./ar_plane_anchors_enumerate_anchors_f.md)
  Enumerates a collection of plane anchors using a function.
- [ar_plane_anchors_get_count](./ar_plane_anchors_get_count.md)
  Gets the number of plane anchors in a collection.
- [ar_plane_anchor_get_surface_classification](./ar_plane_anchor_get_surface_classification.md)
  Get the surface classification of a plane anchor.
- [ar_plane_detection_configuration_t](./ar_plane_detection_configuration_t.md)
  Configuration for plane detection.
- [ar_plane_detection_provider_create](./ar_plane_detection_provider_create.md)
  Creates a plane detection provider for the types of planes you want to detect.
- [ar_plane_detection_provider_is_supported](./ar_plane_detection_provider_is_supported.md)
  Returns a Boolean value that indicates whether the current runtime environment supports plane detection providers.
- [ar_plane_geometry_get_plane_extent](./ar_plane_geometry_get_plane_extent.md)
  Gets the size of a plane.
- [ar_plane_geometry_get_mesh_vertices](./ar_plane_geometry_get_mesh_vertices.md)
  Gets the vertices in the mesh that describes a plane.
- [ar_plane_geometry_get_mesh_faces](./ar_plane_geometry_get_mesh_faces.md)
  Gets the faces in the mesh that describes a plane.
- [ar_plane_detection_provider_get_required_authorization_type](./ar_plane_detection_provider_get_required_authorization_type.md)
  Gets the types of authorizations necessary for detecting planes.
- [ar_plane_detection_configuration_create](./ar_plane_detection_configuration_create.md)
  Creates a plane detection configuration.
- [ar_plane_detection_configuration_set_alignment](./ar_plane_detection_configuration_set_alignment.md)
  Sets the plane alignments that you want the provider to detect.
- [ar_plane_detection_provider_set_update_handler](./ar_plane_detection_provider_set_update_handler.md)
  Sets the handler for receiving plane detection updates.
- [ar_plane_detection_provider_set_update_handler_f](./ar_plane_detection_provider_set_update_handler_f.md)
  Sets the function for receiving plane detection updates.
- [ar_plane_extent_t](./ar_plane_extent_t.md)
  The size of a plane.
- [ar_plane_extent_get_height](./ar_plane_extent_get_height.md)
  Gets the height of a plane.
- [ar_plane_extent_get_plane_anchor_from_plane_extent_transform](./ar_plane_extent_get_plane_anchor_from_plane_extent_transform.md)
  Gets the transform from a plane extent to the plane anchor’s coordinate system.
- [ar_plane_extent_get_width](./ar_plane_extent_get_width.md)
  Gets the width of a plane.
- [ar_plane_geometry_t](./ar_plane_geometry_t.md)
  The geometry of a plane anchor.
- [ar_plane_detection_update_handler_t](./ar_plane_detection_update_handler_t.md)
  A handler for receiving updates to plane anchors.
- [ar_plane_anchors_enumerator_function_t](./ar_plane_anchors_enumerator_function_t.md)
  Function for enumerating a collection of plane anchors.
- [ar_plane_detection_update_handler_function_t](./ar_plane_detection_update_handler_function_t.md)
  Function called when there are updates to plane anchors.
- [ARPlaneClassificationStatus](./arplaneclassificationstatus.md)
  Possible states of ARKit’s process for classifying plane anchors.
- [ar_surface_classification_t](./ar_surface_classification_t.md)
  A value describing the classification of a surface.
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
- [ar_world_tracking_provider_is_supported](./ar_world_tracking_provider_is_supported.md)
  Returns a Boolean value that indicates whether the current runtime environment supports world tracking providers.
- [ar_world_tracking_provider_query_device_anchor_at_timestamp](./ar_world_tracking_provider_query_device_anchor_at_timestamp.md)
  Queries the predicted pose of the current device at a given time.
- [ar_world_tracking_provider_add_anchor](./ar_world_tracking_provider_add_anchor.md)
  Adds a world anchor you supply to the set of currently tracked anchors.
- [ar_world_tracking_provider_add_anchor_f](./ar_world_tracking_provider_add_anchor_f.md)
  Adds a world anchor you supply to the set of currently tracked anchors.
- [ar_world_tracking_provider_get_required_authorization_type](./ar_world_tracking_provider_get_required_authorization_type.md)
  Gets the types of authorizations required to track world anchors.
- [ar_world_tracking_provider_set_anchor_update_handler](./ar_world_tracking_provider_set_anchor_update_handler.md)
  Sets the handler for receiving world tracking updates.
- [ar_world_tracking_provider_set_anchor_update_handler_f](./ar_world_tracking_provider_set_anchor_update_handler_f.md)
  Set the function for receiving world tracking anchor updates.
- [ar_world_tracking_provider_remove_anchor_with_identifier](./ar_world_tracking_provider_remove_anchor_with_identifier.md)
  Removes a world anchor from a world tracking provider using its identifier.
- [ar_world_tracking_provider_remove_anchor](./ar_world_tracking_provider_remove_anchor.md)
  Removes a world anchor from a world tracking provider.
- [ar_world_tracking_provider_remove_anchor_f](./ar_world_tracking_provider_remove_anchor_f.md)
  Removes a world anchor from a world tracking provider.
- [ar_world_tracking_provider_remove_all_anchors](./ar_world_tracking_provider_remove_all_anchors.md)
  Removes all known world anchors from the world tracking provider asynchronously.
- [ar_world_tracking_provider_remove_all_anchors_f](./ar_world_tracking_provider_remove_all_anchors_f.md)
  Removes all known world anchors from the world tracking provider asynchronously.
- [ar_world_tracking_provider_remove_anchor_with_identifier_f](./ar_world_tracking_provider_remove_anchor_with_identifier_f.md)
  Removes a world anchor from a world tracking provider using its identifier.
- [ar_world_tracking_provider_set_world_anchor_sharing_availability_update_handler](./ar_world_tracking_provider_set_world_anchor_sharing_availability_update_handler.md)
  Set the handler for receiving world anchor sharing availability updates.
- [ar_world_tracking_provider_set_world_anchor_sharing_availability_update_handler_f](./ar_world_tracking_provider_set_world_anchor_sharing_availability_update_handler_f.md)
  Set the function for receiving world anchor sharing availability updates
- [ar_world_tracking_configuration_t](./ar_world_tracking_configuration_t.md)
  Configuration for world tracking.
- [ar_device_anchor_t](./ar_device_anchor_t.md)
  An anchor representing the device’s position and orientation.
- [ar_device_anchor_create](./ar_device_anchor_create.md)
  Create a device anchor.
- [ar_device_anchor_query_status_t](./ar_device_anchor_query_status_t.md)
  Return status enum values for getting the device anchor at a specified timestamp from the world tracking provider.
- [ar_world_anchors_enumerator_function_t](./ar_world_anchors_enumerator_function_t.md)
  Function for enumerating a collection of world anchors.
- [ar_world_tracking_add_anchor_completion_handler_function_t](./ar_world_tracking_add_anchor_completion_handler_function_t.md)
  Function called when a request to add a world anchor has completed (successfully or not).
- [ar_world_tracking_anchor_update_handler_function_t](./ar_world_tracking_anchor_update_handler_function_t.md)
  Function called when there are updates to world anchors. This includes updates to persisted world anchors from previous runs of the app.
- [ar_world_tracking_remove_anchor_completion_handler_function_t](./ar_world_tracking_remove_anchor_completion_handler_function_t.md)
  Function called when a request to remove a world anchor has completed (successfully or not).
- [ar_world_tracking_provider_t](./ar_world_tracking_provider_t.md)
  A source of live data about the device pose and anchors in a person’s surroundings.
- [ar_world_anchor_get_origin_from_anchor_transform_with_correction](./ar_world_anchor_get_origin_from_anchor_transform_with_correction.md)
  Get the transform from an anchor to the origin coordinate system.
- [ar_camera_position_t](./ar_camera_position_t.md)
  Option set describing physical position of a camera sensor on the device relative to the user.
- [ar_camera_type_t](./ar_camera_type_t.md)
  A value describing a type of camera.
- [ar_device_anchor_tracking_state_t](./ar_device_anchor_tracking_state_t.md)
  Values that describe the tracking states of a device anchor.
- [ar_world_tracking_error_code_t](./ar_world_tracking_error_code_t.md)
  The error codes for errors that world tracking providers throw.
- [ar_session_error_code_t](./ar_session_error_code_t.md)
  The error codes for ARKit sessions.
### Scene reconstruction
- [ar_scene_reconstruction_configuration_t](./ar_scene_reconstruction_configuration_t.md)
  Configuration for scene reconstruction.
- [ar_scene_reconstruction_mode_t](./ar_scene_reconstruction_mode_t.md)
  The additional kinds of information you can request about a person’s surroundings.
- [ar_scene_reconstruction_provider_create](./ar_scene_reconstruction_provider_create.md)
  Creates a provider that reconstructs the person’s surroundings.
- [ar_scene_reconstruction_provider_is_supported](./ar_scene_reconstruction_provider_is_supported.md)
  Returns a Boolean value that indicates whether the current runtime environment supports scene reconstruction providers.
- [ar_scene_reconstruction_provider_get_required_authorization_type](./ar_scene_reconstruction_provider_get_required_authorization_type.md)
  Gets the types of authorizations needed to run scene reconstruction.
- [ar_scene_reconstruction_configuration_create](./ar_scene_reconstruction_configuration_create.md)
  Creates a scene reconstruction configuration.
- [ar_scene_reconstruction_configuration_get_scene_reconstruction_mode](./ar_scene_reconstruction_configuration_get_scene_reconstruction_mode.md)
  Gets the scene reconstruction mode.
- [ar_scene_reconstruction_configuration_set_scene_reconstruction_mode](./ar_scene_reconstruction_configuration_set_scene_reconstruction_mode.md)
  Sets the scene reconstruction mode.
- [ar_scene_reconstruction_provider_set_update_handler](./ar_scene_reconstruction_provider_set_update_handler.md)
  Sets the handler for receiving scene reconstruction updates.
- [ar_scene_reconstruction_provider_set_update_handler_f](./ar_scene_reconstruction_provider_set_update_handler_f.md)
  Sets the handler for receiving scene reconstruction updates.
- [ar_mesh_classification_t](./ar_mesh_classification_t.md)
  The kinds of classification a mesh anchor can have.
- [ar_mesh_anchor_get_geometry](./ar_mesh_anchor_get_geometry.md)
  Gets the shape of a mesh anchor.
- [ar_mesh_anchors_enumerate_anchors](./ar_mesh_anchors_enumerate_anchors.md)
  Enumerates a collection of mesh anchors.
- [ar_mesh_anchors_enumerate_anchors_f](./ar_mesh_anchors_enumerate_anchors_f.md)
  Enumerates a collection of mesh anchors using a function.
- [ar_mesh_anchors_get_count](./ar_mesh_anchors_get_count.md)
  Gets the number of mesh anchors in the collection.
- [ar_mesh_anchor_get_origin_from_anchor_transform_with_correction](./ar_mesh_anchor_get_origin_from_anchor_transform_with_correction.md)
  Get the transform from an anchor to the origin coordinate system.
- [ar_mesh_geometry_get_classification](./ar_mesh_geometry_get_classification.md)
  Gets the classification of each face in the mesh.
- [ar_mesh_geometry_get_faces](./ar_mesh_geometry_get_faces.md)
  Gets the faces of the mesh.
- [ar_mesh_geometry_get_normals](./ar_mesh_geometry_get_normals.md)
  Gets the normals of the mesh.
- [ar_mesh_geometry_get_vertices](./ar_mesh_geometry_get_vertices.md)
  Gets the vertices of the mesh.
- [ar_scene_reconstruction_provider_t](./ar_scene_reconstruction_provider_t.md)
  A source of live data about the shape of a person’s surroundings.
- [ar_scene_reconstruction_update_handler_t](./ar_scene_reconstruction_update_handler_t.md)
  A handler for receiving updates to mesh anchors.
- [ar_scene_reconstruction_update_handler_function_t](./ar_scene_reconstruction_update_handler_function_t.md)
  Function called when there are updates to mesh anchors.
### Hand tracking
- [ar_hand_chirality_t](./ar_hand_chirality_t.md)
  The values identifying hand chirality.
- [ar_hand_anchor_create](./ar_hand_anchor_create.md)
  Creates a hand anchor.
- [ar_hand_anchor_get_chirality](./ar_hand_anchor_get_chirality.md)
  Gets the value that indicates whether the hand is a left or right hand.
- [ar_hand_anchor_get_fidelity](./ar_hand_anchor_get_fidelity.md)
  Get the fidelity of the hand anchor.
- [ar_hand_anchor_get_origin_from_anchor_transform_with_correction](./ar_hand_anchor_get_origin_from_anchor_transform_with_correction.md)
  Get the transform from an anchor to the origin coordinate system.
- [ar_hand_tracking_configuration_t](./ar_hand_tracking_configuration_t.md)
  Configuration for hand tracking.
- [ar_hand_tracking_provider_create](./ar_hand_tracking_provider_create.md)
  Creates a hand tracking provider.
- [ar_hand_tracking_provider_is_supported](./ar_hand_tracking_provider_is_supported.md)
  Returns a Boolean value that indicates whether the current runtime environment supports hand tracking providers.
- [ar_hand_tracking_provider_get_latest_anchors](./ar_hand_tracking_provider_get_latest_anchors.md)
  Fetches the most recent hand anchors for each hand.
- [ar_hand_tracking_provider_get_required_authorization_type](./ar_hand_tracking_provider_get_required_authorization_type.md)
  Gets the types of authorizations required to track hands.
- [ar_hand_tracking_configuration_create](./ar_hand_tracking_configuration_create.md)
  Create a hand tracking configuration.
- [ar_hand_tracking_provider_set_update_handler](./ar_hand_tracking_provider_set_update_handler.md)
  Sets the handler for receiving hand tracking updates.
- [ar_hand_tracking_provider_set_update_handler_f](./ar_hand_tracking_provider_set_update_handler_f.md)
  Sets the function for receiving hand tracking updates.
- [ar_hand_skeleton_joint_name_forearm_arm](./ar_hand_skeleton_joint_name_t/ar_hand_skeleton_joint_name_forearm_arm.md)
  Joint names in the hand skeleton.
- [ar_hand_skeleton_joint_name_forearm_wrist](./ar_hand_skeleton_joint_name_t/ar_hand_skeleton_joint_name_forearm_wrist.md)
  Joint names in the hand skeleton.
- [ar_hand_skeleton_joint_name_index_finger_intermediate_base](./ar_hand_skeleton_joint_name_t/ar_hand_skeleton_joint_name_index_finger_intermediate_base.md)
  Joint names in the hand skeleton.
- [ar_hand_skeleton_joint_name_index_finger_intermediate_tip](./ar_hand_skeleton_joint_name_t/ar_hand_skeleton_joint_name_index_finger_intermediate_tip.md)
  Joint names in the hand skeleton.
- [ar_hand_skeleton_joint_name_index_finger_knuckle](./ar_hand_skeleton_joint_name_t/ar_hand_skeleton_joint_name_index_finger_knuckle.md)
  Joint names in the hand skeleton.
- [ar_hand_skeleton_joint_name_index_finger_metacarpal](./ar_hand_skeleton_joint_name_t/ar_hand_skeleton_joint_name_index_finger_metacarpal.md)
  Joint names in the hand skeleton.
- [ar_hand_skeleton_joint_name_index_finger_tip](./ar_hand_skeleton_joint_name_t/ar_hand_skeleton_joint_name_index_finger_tip.md)
  Joint names in the hand skeleton.
- [ar_hand_skeleton_joint_name_little_finger_intermediate_base](./ar_hand_skeleton_joint_name_t/ar_hand_skeleton_joint_name_little_finger_intermediate_base.md)
  Joint names in the hand skeleton.
- [ar_hand_skeleton_joint_name_little_finger_intermediate_tip](./ar_hand_skeleton_joint_name_t/ar_hand_skeleton_joint_name_little_finger_intermediate_tip.md)
  Joint names in the hand skeleton.
- [ar_hand_skeleton_joint_name_little_finger_knuckle](./ar_hand_skeleton_joint_name_t/ar_hand_skeleton_joint_name_little_finger_knuckle.md)
  Joint names in the hand skeleton.
- [ar_hand_skeleton_joint_name_little_finger_metacarpal](./ar_hand_skeleton_joint_name_t/ar_hand_skeleton_joint_name_little_finger_metacarpal.md)
  Joint names in the hand skeleton.
- [ar_hand_skeleton_joint_name_little_finger_tip](./ar_hand_skeleton_joint_name_t/ar_hand_skeleton_joint_name_little_finger_tip.md)
  Joint names in the hand skeleton.
- [ar_hand_skeleton_joint_name_middle_finger_intermediate_base](./ar_hand_skeleton_joint_name_t/ar_hand_skeleton_joint_name_middle_finger_intermediate_base.md)
  Joint names in the hand skeleton.
- [ar_hand_skeleton_joint_name_middle_finger_intermediate_tip](./ar_hand_skeleton_joint_name_t/ar_hand_skeleton_joint_name_middle_finger_intermediate_tip.md)
  Joint names in the hand skeleton.
- [ar_hand_skeleton_joint_name_middle_finger_knuckle](./ar_hand_skeleton_joint_name_t/ar_hand_skeleton_joint_name_middle_finger_knuckle.md)
  Joint names in the hand skeleton.
- [ar_hand_skeleton_joint_name_middle_finger_metacarpal](./ar_hand_skeleton_joint_name_t/ar_hand_skeleton_joint_name_middle_finger_metacarpal.md)
  Joint names in the hand skeleton.
- [ar_hand_skeleton_joint_name_middle_finger_tip](./ar_hand_skeleton_joint_name_t/ar_hand_skeleton_joint_name_middle_finger_tip.md)
  Joint names in the hand skeleton.
- [ar_hand_skeleton_joint_name_ring_finger_intermediate_base](./ar_hand_skeleton_joint_name_t/ar_hand_skeleton_joint_name_ring_finger_intermediate_base.md)
  Joint names in the hand skeleton.
- [ar_hand_skeleton_joint_name_ring_finger_intermediate_tip](./ar_hand_skeleton_joint_name_t/ar_hand_skeleton_joint_name_ring_finger_intermediate_tip.md)
  Joint names in the hand skeleton.
- [ar_hand_skeleton_joint_name_ring_finger_knuckle](./ar_hand_skeleton_joint_name_t/ar_hand_skeleton_joint_name_ring_finger_knuckle.md)
  Joint names in the hand skeleton.
- [ar_hand_skeleton_joint_name_ring_finger_metacarpal](./ar_hand_skeleton_joint_name_t/ar_hand_skeleton_joint_name_ring_finger_metacarpal.md)
  Joint names in the hand skeleton.
- [ar_hand_skeleton_joint_name_ring_finger_tip](./ar_hand_skeleton_joint_name_t/ar_hand_skeleton_joint_name_ring_finger_tip.md)
  Joint names in the hand skeleton.
- [ar_hand_skeleton_joint_name_thumb_intermediate_base](./ar_hand_skeleton_joint_name_t/ar_hand_skeleton_joint_name_thumb_intermediate_base.md)
  Joint names in the hand skeleton.
- [ar_hand_skeleton_joint_name_thumb_intermediate_tip](./ar_hand_skeleton_joint_name_t/ar_hand_skeleton_joint_name_thumb_intermediate_tip.md)
  Joint names in the hand skeleton.
- [ar_hand_skeleton_joint_name_thumb_knuckle](./ar_hand_skeleton_joint_name_t/ar_hand_skeleton_joint_name_thumb_knuckle.md)
  Joint names in the hand skeleton.
- [ar_hand_skeleton_joint_name_thumb_tip](./ar_hand_skeleton_joint_name_t/ar_hand_skeleton_joint_name_thumb_tip.md)
  Joint names in the hand skeleton.
- [ar_hand_skeleton_joint_name_wrist](./ar_hand_skeleton_joint_name_t/ar_hand_skeleton_joint_name_wrist.md)
  Joint names in the hand skeleton.
- [ar_hand_chirality_left](./ar_hand_chirality_t/ar_hand_chirality_left.md)
  A left hand.
- [ar_hand_chirality_right](./ar_hand_chirality_t/ar_hand_chirality_right.md)
  A right hand.
- [ar_hand_tracking_provider_t](./ar_hand_tracking_provider_t.md)
  A source of live data about the position of a person’s hands and hand joints.
- [ar_hand_tracking_update_handler_t](./ar_hand_tracking_update_handler_t.md)
  A handler for receiving updates to hand anchors.
- [ar_hand_tracking_update_handler_function_t](./ar_hand_tracking_update_handler_function_t.md)
  Function to be called when there are updates to hand tracking.
- [ar_hand_fidelity_t](./ar_hand_fidelity_t.md)
  Enum for hand fidelity.
### Image tracking
- [ar_image_anchor_get_estimated_scale_factor](./ar_image_anchor_get_estimated_scale_factor.md)
  Gets the estimated scale factor between the tracked image’s physical size and the reference image’s size.
- [ar_image_anchor_get_reference_image](./ar_image_anchor_get_reference_image.md)
  Gets the reference image that this image anchor tracks.
- [ar_image_anchors_enumerate_anchors](./ar_image_anchors_enumerate_anchors.md)
  Enumerates a collection of image anchors.
- [ar_image_anchors_enumerate_anchors_f](./ar_image_anchors_enumerate_anchors_f.md)
  Enumerates a collection of image anchors using a function.
- [ar_image_anchors_get_count](./ar_image_anchors_get_count.md)
  Gets the number of image anchors in the collection.
- [ar_image_tracking_provider_create](./ar_image_tracking_provider_create.md)
  Creates an image tracking provider that tracks the reference images you supply.
- [ar_image_tracking_provider_is_supported](./ar_image_tracking_provider_is_supported.md)
  Returns a Boolean value that indicates whether the current runtime environment supports image tracking providers.
- [ar_image_tracking_provider_get_required_authorization_type](./ar_image_tracking_provider_get_required_authorization_type.md)
  Gets the types of authorizations required to track images.
- [ar_image_tracking_provider_set_update_handler](./ar_image_tracking_provider_set_update_handler.md)
  Sets the handler for receiving image tracking updates.
- [ar_image_tracking_provider_set_update_handler_f](./ar_image_tracking_provider_set_update_handler_f.md)
  Sets the function for receiving image tracking updates.
- [ar_image_tracking_configuration_add_reference_images](./ar_image_tracking_configuration_add_reference_images.md)
  Adds reference images to the set to be tracked.
- [ar_image_tracking_configuration_create](./ar_image_tracking_configuration_create.md)
  Creates an image tracking configuration.
- [ar_image_tracking_configuration_t](./ar_image_tracking_configuration_t.md)
  Configuration for image tracking.
- [ar_image_tracking_provider_copy_all_image_anchors](./ar_image_tracking_provider_copy_all_image_anchors.md)
  Copy all image anchors.
- [ar_reference_images_t](./ar_reference_images_t.md)
  A collection of reference images.
- [ar_reference_images_enumerator_t](./ar_reference_images_enumerator_t.md)
  A handler for enumerating a collection of reference images.
- [ar_reference_images_add_image](./ar_reference_images_add_image.md)
  Adds a reference image to a collection.
- [ar_reference_images_add_images](./ar_reference_images_add_images.md)
  Adds multiple reference images to a collection.
- [ar_reference_images_create](./ar_reference_images_create.md)
  Creates an empty collection of reference images.
- [ar_reference_images_enumerate_images](./ar_reference_images_enumerate_images.md)
  Enumerates a collection of reference images.
- [ar_reference_images_enumerate_images_f](./ar_reference_images_enumerate_images_f.md)
  Enumerates a collection of reference images using a function.
- [ar_reference_images_get_count](./ar_reference_images_get_count.md)
  Gets the number of reference images in a collection.
- [ar_reference_images_load_reference_images_in_group](./ar_reference_images_load_reference_images_in_group.md)
  Creates multiple reference images based on their group name in an asset catalog.
- [ar_reference_image_create_from_cgimage](./ar_reference_image_create_from_cgimage.md)
  Creates a reference image from a Core Graphics image.
- [ar_reference_image_create_from_pixel_buffer](./ar_reference_image_create_from_pixel_buffer.md)
  Creates a reference image from a pixel buffer.
- [ar_reference_image_get_name](./ar_reference_image_get_name.md)
  Gets the name of a reference image.
- [ar_reference_image_set_name](./ar_reference_image_set_name.md)
  Sets the name of a reference image.
- [ar_reference_image_get_physical_height](./ar_reference_image_get_physical_height.md)
  Gets the height, in meters, of a reference image in the real world.
- [ar_reference_image_get_physical_width](./ar_reference_image_get_physical_width.md)
  Gets the width, in meters, of a reference image in the real world.
- [ar_image_tracking_provider_t](./ar_image_tracking_provider_t.md)
  A source of live data about a 2D image’s position in a person’s surroundings.
- [ar_image_tracking_update_handler_t](./ar_image_tracking_update_handler_t.md)
  A handler for receiving updates to image anchors.
- [ar_reference_image_t](./ar_reference_image_t.md)
  A 2D image the system uses as a reference to find the same image in a person’s surroundings.
- [ar_image_anchors_enumerator_function_t](./ar_image_anchors_enumerator_function_t.md)
  Function for enumerating a collection of image anchors.
- [ar_image_tracking_update_handler_function_t](./ar_image_tracking_update_handler_function_t.md)
  Function called when there are updates to image anchors.
- [ar_reference_images_enumerator_function_t](./ar_reference_images_enumerator_function_t.md)
  Function for enumerating a collection of reference images.
- [ar_image_anchor_get_origin_from_anchor_transform_with_correction](./ar_image_anchor_get_origin_from_anchor_transform_with_correction.md)
  Get the transform from an anchor to the origin coordinate system.
### Accessory tracking
- [ar_accessories_enumerator_function_t](./ar_accessories_enumerator_function_t.md)
  Function for enumerating a collection of accessories.
- [ar_accessories_enumerator_t](./ar_accessories_enumerator_t.md)
  Handler for enumerating a collection of accessories.
- [ar_accessories_t](./ar_accessories_t.md)
  A collection of accessories.
- [ar_accessory_anchor_t](./ar_accessory_anchor_t.md)
  An anchor that represents an accessory.
- [ar_accessory_anchors_enumerator_function_t](./ar_accessory_anchors_enumerator_function_t.md)
  Function for enumerating a collection of accessory anchors.
- [ar_accessory_anchors_enumerator_t](./ar_accessory_anchors_enumerator_t.md)
  Handler for enumerating a collection of accessory anchors.
- [ar_accessory_anchors_t](./ar_accessory_anchors_t.md)
  A collection of accessory anchors.
- [ar_accessory_device_load_completion_handler_function_t](./ar_accessory_device_load_completion_handler_function_t.md)
  Function triggered when a request to load an accessory from a `GCDevice` has completed.
- [ar_accessory_device_load_completion_handler_t](./ar_accessory_device_load_completion_handler_t.md)
  Handler triggered when a request to load an accessory from a `GCDevice` has completed.
- [ar_accessory_t](./ar_accessory_t.md)
  An accessory that can be tracked in the physical environment, such as a game controller or stylus.
- [ar_accessory_tracking_configuration_t](./ar_accessory_tracking_configuration_t.md)
  Configuration for accessory tracking.
- [ar_accessory_tracking_provider_t](./ar_accessory_tracking_provider_t.md)
  A data provider for accessory tracking.
- [ar_accessory_tracking_update_handler_function_t](./ar_accessory_tracking_update_handler_function_t.md)
  Function called when there are updates to accessory anchors.
- [ar_accessory_tracking_update_handler_t](./ar_accessory_tracking_update_handler_t.md)
  Handler called when there are updates to accessory anchors.
- [ar_accessory_location_name_aim](./ar_accessory_location_name_aim.md)
  Pre-defined accessory location name for spatial gamepad and stylus aim point.
- [ar_accessory_location_name_grip](./ar_accessory_location_name_grip.md)
  Pre-defined accessory location name for spatial gamepad grip.
- [ar_accessory_location_name_grip_surface](./ar_accessory_location_name_grip_surface.md)
  Pre-defined accessory location name for spatial gamepad grip surface.
- [ar_accessories_add_accessories](./ar_accessories_add_accessories.md)
  Add accessories to a collection.
- [ar_accessories_add_accessory](./ar_accessories_add_accessory.md)
  Add an accessory to a collection.
- [ar_accessories_create](./ar_accessories_create.md)
  Create an empty collection of accessories.
- [ar_accessories_enumerate_accessories](./ar_accessories_enumerate_accessories.md)
  Enumerate a collection of accessories.
- [ar_accessories_enumerate_accessories_f](./ar_accessories_enumerate_accessories_f.md)
  Enumerates a collection of accessories using a function.
- [ar_accessories_get_count](./ar_accessories_get_count.md)
  Get the count of accessories in the collection.
- [ar_accessories_remove_accessory](./ar_accessories_remove_accessory.md)
  Remove an accessory from a collection.
- [ar_accessories_remove_accessories](./ar_accessories_remove_accessories.md)
  Remove accessories from a collection.
- [ar_accessory_anchor_create](./ar_accessory_anchor_create.md)
  Create an uninitialized accessory anchor.
- [ar_accessory_anchor_get_accessory](./ar_accessory_anchor_get_accessory.md)
  Returns the accessory that is being tracked by the anchor.
- [ar_accessory_anchor_get_anchor_from_location_transform_with_correction](./ar_accessory_anchor_get_anchor_from_location_transform_with_correction.md)
  Get the transform from an anchor to the coordinate system of a location on the accessory.
- [ar_accessory_anchor_get_angular_velocity](./ar_accessory_anchor_get_angular_velocity.md)
  Get the estimated angular velocity of the accessory in the local coordinate system.
- [ar_accessory_anchor_get_held_chirality](./ar_accessory_anchor_get_held_chirality.md)
  Get the held state of this accessory anchor.
- [ar_accessory_anchor_get_identifier](./ar_accessory_anchor_get_identifier.md)
  Get the identifier of an anchor.
- [ar_accessory_anchor_get_origin_from_anchor_transform](./ar_accessory_anchor_get_origin_from_anchor_transform.md)
  Get the transform from an anchor to the origin coordinate system.
- [ar_accessory_anchor_get_origin_from_anchor_transform_with_correction](./ar_accessory_anchor_get_origin_from_anchor_transform_with_correction.md)
  Get the transform from an anchor to the origin coordinate system.
- [ar_accessory_anchor_get_timestamp](./ar_accessory_anchor_get_timestamp.md)
  Get the timestamp corresponding to the accessory anchor.
- [ar_accessory_anchor_get_tracking_state](./ar_accessory_anchor_get_tracking_state.md)
  Get the tracking state of the accessory anchor.
- [ar_accessory_anchor_get_velocity](./ar_accessory_anchor_get_velocity.md)
  Get the estimated velocity of the accessory in the local coordinate system.
- [ar_accessory_anchor_is_equal_to_accessory_anchor](./ar_accessory_anchor_is_equal_to_accessory_anchor.md)
  Returns a Boolean value that indicates whether the two accessory anchors are equal.
- [ar_accessory_anchor_is_held](./ar_accessory_anchor_is_held.md)
  Returns a Boolean value that indicates whether the accessory is held.
- [ar_accessory_anchor_is_tracked](./ar_accessory_anchor_is_tracked.md)
  Determine whether an accessory anchor is tracked.
- [ar_accessory_anchors_enumerate_anchors](./ar_accessory_anchors_enumerate_anchors.md)
  Enumerate a collection of accessory anchors.
- [ar_accessory_anchors_enumerate_anchors_f](./ar_accessory_anchors_enumerate_anchors_f.md)
  Enumerates a collection of accessory anchors using a function.
- [ar_accessory_anchors_get_count](./ar_accessory_anchors_get_count.md)
  Get the count of accessory anchors in the collection.
- [ar_accessory_copy_location_names](./ar_accessory_copy_location_names.md)
  Gets the names of locations with pre-defined coordinate systems available for this accessory.
- [ar_accessory_get_identifier](./ar_accessory_get_identifier.md)
  Get identifier for the accessory.
- [ar_accessory_get_inherent_chirality](./ar_accessory_get_inherent_chirality.md)
  Get inherent chirality for the accessory (what hand it is designed to be held in).
- [ar_accessory_get_name](./ar_accessory_get_name.md)
  Get an accessory’s name.
- [ar_accessory_get_source_device](./ar_accessory_get_source_device.md)
  Gets the `GCDevice` that was used to initialize the accessory.
- [ar_accessory_get_source_type](./ar_accessory_get_source_type.md)
  Gets type of source that was used to load an accessory.
- [ar_accessory_get_usdz_file_path](./ar_accessory_get_usdz_file_path.md)
  Get path to a USDZ file for the accessory, if it has one.
- [ar_accessory_is_equal_to_accessory](./ar_accessory_is_equal_to_accessory.md)
  Indicates whether two accessories are equal.
- [ar_accessory_load_from_device](./ar_accessory_load_from_device.md)
  Load an accessory from a `GCDevice`.
- [ar_accessory_load_from_device_f](./ar_accessory_load_from_device_f.md)
  Load an accessory from a `GCDevice`.
- [ar_accessory_tracking_configuration_create](./ar_accessory_tracking_configuration_create.md)
  Create an accessory tracking configuration.
- [ar_accessory_tracking_configuration_set_accessories](./ar_accessory_tracking_configuration_set_accessories.md)
  Set accessories to track for the configuration.
- [ar_accessory_tracking_provider_create](./ar_accessory_tracking_provider_create.md)
  Create an accessory tracking provider.
- [ar_accessory_tracking_provider_get_latest_anchors](./ar_accessory_tracking_provider_get_latest_anchors.md)
  Retrieves the latest anchors updated with the most recent inertial data.
- [ar_accessory_tracking_provider_get_required_authorization_type](./ar_accessory_tracking_provider_get_required_authorization_type.md)
  Get the authorization type required by the accessory tracking provider.
- [ar_accessory_tracking_provider_is_supported](./ar_accessory_tracking_provider_is_supported.md)
  Determines whether this device supports the accessory tracking provider.
- [ar_accessory_tracking_provider_predict_anchor_at_timestamp](./ar_accessory_tracking_provider_predict_anchor_at_timestamp.md)
  Predict an accessory anchor to a target timestamp.
- [ar_accessory_tracking_provider_set_update_handler](./ar_accessory_tracking_provider_set_update_handler.md)
  Set the handler for receiving accessory anchor updates.
- [ar_accessory_tracking_provider_set_update_handler_f](./ar_accessory_tracking_provider_set_update_handler_f.md)
  Set the function for receiving accessory tracking updates.
- [ar_accessory_tracking_provider_update_accessories](./ar_accessory_tracking_provider_update_accessories.md)
  Update the accessories being tracked by a provider.
- [ar_accessory_tracking_provider_update_accessories_f](./ar_accessory_tracking_provider_update_accessories_f.md)
  Update the accessories being tracked by a provider.
- [ar_accessory_anchor_tracking_state_t](./ar_accessory_anchor_tracking_state_t.md)
  Tracking status for accessory anchors.
- [ar_accessory_chirality_t](./ar_accessory_chirality_t.md)
  The chirality of an accessory.
- [ar_accessory_source_type_t](./ar_accessory_source_type_t.md)
  The type of input that was used to initialize an `ar_accessory_t`.
- [ar_accessory_tracking_error_code_t](./ar_accessory_tracking_error_code_t.md)
  Error codes specific to accessory tracking.
- [ar_transform_correction_t](./ar_transform_correction_t.md)
  A correction type to apply for transforms returned from ARKit APIs.
- [ar_accessory_tracking_update_accessories_completion_handler_function_t](./ar_accessory_tracking_update_accessories_completion_handler_function_t.md)
  Function triggered when a request to update accessories has completed.
- [ar_accessory_tracking_update_accessories_completion_handler_t](./ar_accessory_tracking_update_accessories_completion_handler_t.md)
  Handler triggered when a request to update accessories has completed.
### Camera sampling
- [ar_camera_frame_sample_enumerator_function_t](./ar_camera_frame_sample_enumerator_function_t.md)
  Function for enumerating camera frame samples.
- [ar_camera_frame_sample_enumerator_t](./ar_camera_frame_sample_enumerator_t.md)
  Handler for enumerating camera frame samples.
- [ar_camera_frame_samples_t](./ar_camera_frame_samples_t.md)
  A collection of camera frame samples.
- [ar_camera_frame_get_frame_samples](./ar_camera_frame_get_frame_samples.md)
  Get the collection of camera frame samples for this camera frame.
- [ar_camera_frame_samples_enumerate_frame_samples](./ar_camera_frame_samples_enumerate_frame_samples.md)
  Enumerate all camera frame samples in this collection.
- [ar_camera_frame_samples_enumerate_frame_samples_f](./ar_camera_frame_samples_enumerate_frame_samples_f.md)
  Enumerates all supported camera frame samples for this configuration using a function.
- [ar_camera_frame_samples_get_count](./ar_camera_frame_samples_get_count.md)
  Get the count of camera frame samples in the collection.
- [ar_camera_video_format_get_camera_rectification_type](./ar_camera_video_format_get_camera_rectification_type.md)
  Get the camera rectification type for this video format.
- [ar_camera_rectification_type_t](./ar_camera_rectification_type_t.md)
  A value describing the type of rectification applied to a video format.
### Camera region
- [ar_camera_region_add_anchor_completion_handler_function_t](./ar_camera_region_add_anchor_completion_handler_function_t.md)
  Function called when a request to add a camera region anchor has completed (successfully or not).
- [ar_camera_region_add_anchor_completion_handler_t](./ar_camera_region_add_anchor_completion_handler_t.md)
  Handler called when a request to add a camera region anchor has completed (successfully or not).
- [ar_camera_region_anchor_t](./ar_camera_region_anchor_t.md)
  An anchor representing a camera region with enhanced image processing.
- [ar_camera_region_anchor_update_handler_function_t](./ar_camera_region_anchor_update_handler_function_t.md)
  Function called when there are updates to a specific camera region anchor.
- [ar_camera_region_anchor_update_handler_t](./ar_camera_region_anchor_update_handler_t.md)
  Handler called when there are updates to a specific camera region anchor.
- [ar_camera_region_anchors_enumerator_function_t](./ar_camera_region_anchors_enumerator_function_t.md)
  Function for enumerating a collection of camera region anchors.
- [ar_camera_region_anchors_enumerator_t](./ar_camera_region_anchors_enumerator_t.md)
  Handler for enumerating a collection of camera region anchors.
- [ar_camera_region_anchors_t](./ar_camera_region_anchors_t.md)
  A collection of camera region anchors.
- [ar_camera_region_configuration_t](./ar_camera_region_configuration_t.md)
  Configuration for camera region processing.
- [ar_camera_region_provider_t](./ar_camera_region_provider_t.md)
  A data provider for camera region processing.
- [ar_camera_region_remove_anchor_completion_handler_function_t](./ar_camera_region_remove_anchor_completion_handler_function_t.md)
  Function called when a request to remove a camera region anchor has completed (successfully or not).
- [ar_camera_region_remove_anchor_completion_handler_t](./ar_camera_region_remove_anchor_completion_handler_t.md)
  Handler called when a request to remove a camera region anchor has completed (successfully or not).
- [ar_camera_region_remove_anchor_with_identifier_completion_handler_function_t](./ar_camera_region_remove_anchor_with_identifier_completion_handler_function_t.md)
  Function called when a request to remove a camera region anchor by its identifier has completed (successfully or not).
- [ar_camera_region_remove_anchor_with_identifier_completion_handler_t](./ar_camera_region_remove_anchor_with_identifier_completion_handler_t.md)
  Handler called when a request to remove a camera region anchor by its identifier has completed (successfully or not).
- [ar_camera_region_anchor_create_with_parameters](./ar_camera_region_anchor_create_with_parameters.md)
  Create a camera region anchor using a transform from the anchor to the origin coordinate system, a specified size, and a camera enhancement.
- [ar_camera_region_anchor_get_camera_enhancement](./ar_camera_region_anchor_get_camera_enhancement.md)
  Get the camera enhancement type for a given anchor.
- [ar_camera_region_anchor_get_height](./ar_camera_region_anchor_get_height.md)
  Get the height of a given anchor.
- [ar_camera_region_anchor_get_identifier](./ar_camera_region_anchor_get_identifier.md)
  Get the identifier of an anchor.
- [ar_camera_region_anchor_get_origin_from_anchor_transform](./ar_camera_region_anchor_get_origin_from_anchor_transform.md)
  Get the transform from an anchor to the origin coordinate system.
- [ar_camera_region_anchor_get_pixel_buffer](./ar_camera_region_anchor_get_pixel_buffer.md)
  Get the `CVPixelBufferRef` for this anchor.
- [ar_camera_region_anchor_get_timestamp](./ar_camera_region_anchor_get_timestamp.md)
  Get the timestamp corresponding to an anchor.
- [ar_camera_region_anchor_get_width](./ar_camera_region_anchor_get_width.md)
  Get the width of a given anchor.
- [ar_camera_region_anchor_is_equal_to_camera_region_anchor](./ar_camera_region_anchor_is_equal_to_camera_region_anchor.md)
  Returns a bool value that indicates whether the two camera region anchors are equal.
- [ar_camera_region_anchors_enumerate_anchors](./ar_camera_region_anchors_enumerate_anchors.md)
  Enumerate a collection of camera region anchors.
- [ar_camera_region_anchors_enumerate_anchors_f](./ar_camera_region_anchors_enumerate_anchors_f.md)
  Enumerates a collection of camera region anchors using a function.
- [ar_camera_region_anchors_get_count](./ar_camera_region_anchors_get_count.md)
  Get the count of camera region anchors in a collection.
- [ar_camera_region_configuration_create](./ar_camera_region_configuration_create.md)
  Create a camera region configuration.
- [ar_camera_region_provider_add_camera_region_anchor](./ar_camera_region_provider_add_camera_region_anchor.md)
  Add a camera region anchor to a camera region provider.
- [ar_camera_region_provider_add_camera_region_anchor_f](./ar_camera_region_provider_add_camera_region_anchor_f.md)
  Add a camera region anchor to an camera region provider using a function.
- [ar_camera_region_provider_create](./ar_camera_region_provider_create.md)
  Create a camera region provider.
- [ar_camera_region_provider_get_required_authorization_type](./ar_camera_region_provider_get_required_authorization_type.md)
  Get the authorization type required by the camera region provider.
- [ar_camera_region_provider_is_supported](./ar_camera_region_provider_is_supported.md)
  Determine whether this device supports the camera region provider.
- [ar_camera_region_provider_remove_camera_region_anchor](./ar_camera_region_provider_remove_camera_region_anchor.md)
  Remove a camera region anchor from a camera region provider.
- [ar_camera_region_provider_remove_camera_region_anchor_f](./ar_camera_region_provider_remove_camera_region_anchor_f.md)
  Remove a camera region anchor from a camera region provider using a function.
- [ar_camera_region_provider_remove_camera_region_anchor_with_identifier](./ar_camera_region_provider_remove_camera_region_anchor_with_identifier.md)
  Remove a camera region anchor from a camera region provider by its identifier.
- [ar_camera_region_provider_remove_camera_region_anchor_with_identifier_f](./ar_camera_region_provider_remove_camera_region_anchor_with_identifier_f.md)
  Remove a camera region anchor from a camera region provider by its identifier using a function.
- [ar_camera_region_provider_set_update_handler_for_anchor_with_identifier](./ar_camera_region_provider_set_update_handler_for_anchor_with_identifier.md)
  Set the handler for receiving camera region updates for a specific anchor identifier.
- [ar_camera_region_provider_set_update_handler_for_anchor_with_identifier_f](./ar_camera_region_provider_set_update_handler_for_anchor_with_identifier_f.md)
  Set the function for receiving camera region updates for a specific anchor identifier.
- [ar_camera_region_camera_enhancement_t](./ar_camera_region_camera_enhancement_t.md)
  Enum describing camera enhancement types.
- [ar_camera_region_error_code_t](./ar_camera_region_error_code_t.md)
  Error codes specific to the camera region provider.
- [ar_camera_region_anchor_get_origin_from_anchor_transform_with_correction](./ar_camera_region_anchor_get_origin_from_anchor_transform_with_correction.md)
  Get the transform from an anchor to the origin coordinate system.
### Coordinate spaces
- [ar_coordinate_space_data_t](./ar_coordinate_space_data_t.md)
  Data for sharing coordinate space information between participants.
- [ar_coordinate_space_data_copy_cfdata](./ar_coordinate_space_data_copy_cfdata.md)
  Copy out a `CFDataRef` that archives the coordinate space data.
- [ar_coordinate_space_data_copy_recipient_identifers](./ar_coordinate_space_data_copy_recipient_identifers.md)
  Copy the list of participant identifiers of the intended recipient for this data. Data should be broadcast if the list is empty.
- [ar_coordinate_space_data_create_from_cfdata](./ar_coordinate_space_data_create_from_cfdata.md)
  Create and initialize an `ar_coordinate_space_data_t` object from a `CFDataRef`.
- [ar_coordinate_space_data_copy_recipient_identifiers](./ar_coordinate_space_data_copy_recipient_identifiers.md)
  Copy the list of participant identifiers of the intended recipient for this data. Data should be broadcast if the list is empty.
### Shared coordinate spaces
- [ar_shared_coordinate_space_configuration_t](./ar_shared_coordinate_space_configuration_t.md)
  Configuration for the shared coordinate space provider.
- [ar_shared_coordinate_space_connected_participants_update_handler_function_t](./ar_shared_coordinate_space_connected_participants_update_handler_function_t.md)
  Function called when there are updates to the shared coordinate space participant status.
- [ar_shared_coordinate_space_connected_participants_update_handler_t](./ar_shared_coordinate_space_connected_participants_update_handler_t.md)
  A handler that the provider calls when there is an update to the shared coordinate space connected participants.
- [ar_shared_coordinate_space_provider_t](./ar_shared_coordinate_space_provider_t.md)
  A data provider for shared coordinate spaces across participants.
- [ar_shared_coordinate_space_sharing_status_update_handler_function_t](./ar_shared_coordinate_space_sharing_status_update_handler_function_t.md)
  Function called when there is an update to the shared coordinate space sharing status.
- [ar_shared_coordinate_space_sharing_status_update_handler_t](./ar_shared_coordinate_space_sharing_status_update_handler_t.md)
  A handler that the provider calls when there is an update to the shared coordinate space sharing status.
- [ar_shared_coordinate_provider_set_connected_participants_update_handler_f](./ar_shared_coordinate_provider_set_connected_participants_update_handler_f.md)
  Set the function for receiving shared coordinate space connected participants updates.
- [ar_shared_coordinate_space_configuration_create](./ar_shared_coordinate_space_configuration_create.md)
  Create a shared coordinate space configuration.
- [ar_shared_coordinate_space_provider_copy_next_coordinate_space_data](./ar_shared_coordinate_space_provider_copy_next_coordinate_space_data.md)
  Copy the next collaboration data.
- [ar_shared_coordinate_space_provider_create](./ar_shared_coordinate_space_provider_create.md)
  Create a shared coordinate space provider.
- [ar_shared_coordinate_space_provider_get_participant_identifier](./ar_shared_coordinate_space_provider_get_participant_identifier.md)
  Get the identifier used to identify the participant in the shared coordinate space.
- [ar_shared_coordinate_space_provider_get_required_authorization_type](./ar_shared_coordinate_space_provider_get_required_authorization_type.md)
  Get the authorization type required by the shared coordinate space provider.
- [ar_shared_coordinate_space_provider_is_supported](./ar_shared_coordinate_space_provider_is_supported.md)
  Determines whether this device supports the shared coordinate space provider.
- [ar_shared_coordinate_space_provider_push_data](./ar_shared_coordinate_space_provider_push_data.md)
  Push data to the shared coordinate space provider.
- [ar_shared_coordinate_space_provider_set_connected_participants_update_handler](./ar_shared_coordinate_space_provider_set_connected_participants_update_handler.md)
  Set the handler for receiving shared coordinate space connected participants updates.
- [ar_shared_coordinate_space_provider_set_sharing_status_update_handler](./ar_shared_coordinate_space_provider_set_sharing_status_update_handler.md)
  Set the handler for receiving sharing status updates.
- [ar_shared_coordinate_space_provider_set_sharing_status_update_handler_f](./ar_shared_coordinate_space_provider_set_sharing_status_update_handler_f.md)
  Set the function for receiving sharing status updates.
- [ar_shared_coordinate_space_provider_is_sharing_enabled](./ar_shared_coordinate_space_provider_is_sharing_enabled.md)
  Get the latest sharing status.
### Rendering
- [ar_stereo_properties_configuration_t](./ar_stereo_properties_configuration_t.md)
  Configuration for the stereo properties provider.
- [ar_stereo_properties_provider_t](./ar_stereo_properties_provider_t.md)
  A data provider that provides stereo viewpoint properties.
- [ar_stereo_properties_configuration_create](./ar_stereo_properties_configuration_create.md)
  Create a stereo properties configuration object.
- [ar_stereo_properties_provider_create](./ar_stereo_properties_provider_create.md)
  Create a stereo properties provider.
- [ar_stereo_properties_provider_get_required_authorization_type](./ar_stereo_properties_provider_get_required_authorization_type.md)
  Get the authorization type required by the stereo properties provider.
- [ar_stereo_properties_provider_get_viewpoint_properties](./ar_stereo_properties_provider_get_viewpoint_properties.md)
  Returns the latest viewpoint properties.
- [ar_stereo_properties_provider_is_supported](./ar_stereo_properties_provider_is_supported.md)
  Determines whether this device supports the stereo properties provider.
- [ar_viewpoint_properties_create](./ar_viewpoint_properties_create.md)
  Create an `ar_viewpoint_properties_t`.
- [ar_viewpoint_properties_get_device_from_left_viewpoint_transform](./ar_viewpoint_properties_get_device_from_left_viewpoint_transform.md)
  Get the transformation matrix that converts from the left viewpoint to the device’s coordinate space.
- [ar_viewpoint_properties_get_device_from_right_viewpoint_transform](./ar_viewpoint_properties_get_device_from_right_viewpoint_transform.md)
  Get the transformation matrix that converts from the right viewpoint to the device’s coordinate space.
- [ar_viewpoint_properties_t](./ar_viewpoint_properties_t.md)
  Properties describing the stereo viewpoints of the device.
### Visual fidelity
- [ar_polygon_points_add_point](./ar_polygon_points_add_point.md)
  Adds a single point to the polygon points collection.
- [ar_polygon_points_add_points](./ar_polygon_points_add_points.md)
  Adds multiple points to the polygon points collection.
- [ar_polygon_points_create](./ar_polygon_points_create.md)
  Creates a new empty polygon points collection.
- [ar_polygon_points_get_count](./ar_polygon_points_get_count.md)
  Gets the number of points in the collection.
- [ar_polygon_points_get_point_at_index](./ar_polygon_points_get_point_at_index.md)
  Gets a point at a specific index.
- [ar_polygon_points_is_equal_to_polygon_points](./ar_polygon_points_is_equal_to_polygon_points.md)
  Check if two polygon points collections are equal.
- [ar_polygon_points_t](./ar_polygon_points_t.md)
  A collection of 2D polygon points.
- [ar_reference_object_configuration_t](./ar_reference_object_configuration_t.md)
  Defines a configuration for an individual reference object.
- [ar_field_of_view_anchor_get_identifier](./ar_field_of_view_anchor_get_identifier.md)
  Get the identifier of the field of view anchor.
- [ar_field_of_view_anchor_get_left_polygon_points](./ar_field_of_view_anchor_get_left_polygon_points.md)
  Get the left eye polygon boundary points defining the preset FoV.
- [ar_field_of_view_anchor_get_origin_from_anchor_transform](./ar_field_of_view_anchor_get_origin_from_anchor_transform.md)
  Get the transform from the anchor to the origin coordinate system.
- [ar_field_of_view_anchor_get_origin_from_anchor_transform_with_correction](./ar_field_of_view_anchor_get_origin_from_anchor_transform_with_correction.md)
  Get the transform from an anchor to the origin coordinate system with a transform correction option.
- [ar_field_of_view_anchor_get_right_polygon_points](./ar_field_of_view_anchor_get_right_polygon_points.md)
  Get the right eye polygon boundary points defining the preset FoV.
- [ar_field_of_view_anchor_get_timestamp](./ar_field_of_view_anchor_get_timestamp.md)
  Get the timestamp of the field of view anchor.
- [ar_field_of_view_anchor_is_equal_to_field_of_view_anchor](./ar_field_of_view_anchor_is_equal_to_field_of_view_anchor.md)
  Check if two field of view anchors are equal.
- [ar_field_of_view_create_polygon](./ar_field_of_view_create_polygon.md)
  Create a polygon-based field of view.
- [ar_field_of_view_create_preset_a](./ar_field_of_view_create_preset_a.md)
  Create a preset field of view A.
- [ar_field_of_view_create_preset_b](./ar_field_of_view_create_preset_b.md)
  Create a preset field of view B.
- [ar_field_of_view_create_preset_c](./ar_field_of_view_create_preset_c.md)
  Create a preset field of view C.
- [ar_field_of_view_create_preset_d](./ar_field_of_view_create_preset_d.md)
  Create a preset field of view D.
- [ar_field_of_view_is_valid](./ar_field_of_view_is_valid.md)
  Validate whether a field of view specification is valid.
- [ar_field_of_view_anchor_t](./ar_field_of_view_anchor_t.md)
  An anchor representing a set of field of view boundary polygon points in immersive space.
- [ar_field_of_view_anchor_update_handler_function_t](./ar_field_of_view_anchor_update_handler_function_t.md)
  Function called when a field of view anchor is updated.
- [ar_field_of_view_anchor_update_handler_t](./ar_field_of_view_anchor_update_handler_t.md)
  Handler called when a field of view anchor is updated.
- [ar_field_of_view_t](./ar_field_of_view_t.md)
  Field of view specification.
- [ar_visual_fidelity_configuration_t](./ar_visual_fidelity_configuration_t.md)
  Configuration object for visual fidelity monitoring.
- [ar_visual_fidelity_data_t](./ar_visual_fidelity_data_t.md)
  Visual fidelity data object containing device fit and field of view validation results.
- [ar_visual_fidelity_provider_t](./ar_visual_fidelity_provider_t.md)
  Data provider for visual fidelity monitoring.
- [ar_visual_fidelity_update_handler_function_t](./ar_visual_fidelity_update_handler_function_t.md)
  Function called when visual fidelity data is updated.
- [ar_visual_fidelity_update_handler_t](./ar_visual_fidelity_update_handler_t.md)
  Handler called when visual fidelity data is updated.
- [ar_visual_fidelity_configuration_create](./ar_visual_fidelity_configuration_create.md)
  Create a visual fidelity configuration.
- [ar_visual_fidelity_configuration_set_field_of_view](./ar_visual_fidelity_configuration_set_field_of_view.md)
  Set the field of view specification to monitor.
- [ar_visual_fidelity_configuration_set_present_coaching_alerts](./ar_visual_fidelity_configuration_set_present_coaching_alerts.md)
  Request whether coaching alerts should be automatically presented to the user.
- [ar_visual_fidelity_configuration_set_request_device_fit_updates](./ar_visual_fidelity_configuration_set_request_device_fit_updates.md)
  Request whether device fit updates should be included in fidelity data.
- [ar_visual_fidelity_data_get_device_fit_status](./ar_visual_fidelity_data_get_device_fit_status.md)
  Get the device fit validation status.
- [ar_visual_fidelity_data_is_equal_to_visual_fidelity_data](./ar_visual_fidelity_data_is_equal_to_visual_fidelity_data.md)
  Check if two visual fidelity data instances are equal.
- [ar_visual_fidelity_data_get_timestamp](./ar_visual_fidelity_data_get_timestamp.md)
  Get the timestamp when this validation data was captured.
- [ar_visual_fidelity_data_is_field_of_view_valid](./ar_visual_fidelity_data_is_field_of_view_valid.md)
  Check if the field of view is valid.
- [ar_visual_fidelity_data_is_equal_to_visual_fidelity_data](./ar_visual_fidelity_data_is_equal_to_visual_fidelity_data.md)
  Check if two visual fidelity data instances are equal.
- [ar_visual_fidelity_provider_create](./ar_visual_fidelity_provider_create.md)
  Create a visual fidelity data provider.
- [ar_visual_fidelity_provider_get_required_authorization_type](./ar_visual_fidelity_provider_get_required_authorization_type.md)
  Get the authorization type required by the visual fidelity data provider.
- [ar_visual_fidelity_provider_is_supported](./ar_visual_fidelity_provider_is_supported.md)
  Determine whether this device supports the visual fidelity data provider.
- [ar_visual_fidelity_provider_set_anchor_update_handler](./ar_visual_fidelity_provider_set_anchor_update_handler.md)
  Set the handler for receiving field of view anchor updates.
- [ar_visual_fidelity_provider_set_anchor_update_handler_f](./ar_visual_fidelity_provider_set_anchor_update_handler_f.md)
  Set the function for receiving field of view anchor updates.
- [ar_visual_fidelity_provider_set_update_handler](./ar_visual_fidelity_provider_set_update_handler.md)
  Set the handler for receiving visual fidelity data updates.
- [ar_visual_fidelity_provider_set_update_handler_f](./ar_visual_fidelity_provider_set_update_handler_f.md)
  Set the function for receiving visual fidelity data updates.
- [ar_device_fit_status_t](./ar_device_fit_status_t.md)
  Device fit validation status.
### Object tracking
- [ar_object_tracking_provider_create](./ar_object_tracking_provider_create.md)
  Create an object tracking provider.
- [ar_object_tracking_provider_copy_all_object_anchors](./ar_object_tracking_provider_copy_all_object_anchors.md)
  Copy all object anchors.
- [ar_object_tracking_provider_get_required_authorization_type](./ar_object_tracking_provider_get_required_authorization_type.md)
  Get the authorization type required by the object tracking provider.
- [ar_object_tracking_provider_is_supported](./ar_object_tracking_provider_is_supported.md)
  Determine whether this device supports the object tracking provider.
- [ar_object_tracking_provider_set_update_handler](./ar_object_tracking_provider_set_update_handler.md)
  Set the handler for receiving object tracking updates.
- [ar_object_tracking_provider_set_update_handler_f](./ar_object_tracking_provider_set_update_handler_f.md)
  Set the handler for receiving object tracking updates.
- [ar_object_tracking_error_code_t](./ar_object_tracking_error_code_t.md)
  Error codes that describe object tracking failures.
- [ar_reference_object_configuration_create](./ar_reference_object_configuration_create.md)
  Create a reference object configuration.
- [ar_reference_object_configuration_enable_high_frame_rate_tracking](./ar_reference_object_configuration_enable_high_frame_rate_tracking.md)
  Sets whether high-frame-rate tracking is enabled on this configuration.
- [ar_reference_object_configuration_is_equal_to_reference_object_configuration](./ar_reference_object_configuration_is_equal_to_reference_object_configuration.md)
  Returns a bool value that indicates whether the two reference object configurations are equal.
- [ar_reference_object_configuration_is_high_frame_rate_tracking_enabled](./ar_reference_object_configuration_is_high_frame_rate_tracking_enabled.md)
  Checks whether high-frame-rate tracking is enabled on this configuration.
- [ar_reference_object_load_from_url_with_configuration](./ar_reference_object_load_from_url_with_configuration.md)
  Load a reference object from a URL.
- [ar_reference_object_load_from_url_with_configuration_f](./ar_reference_object_load_from_url_with_configuration_f.md)
  Load a reference object from a URL.
- [ar_reference_object_load_with_name_and_configuration](./ar_reference_object_load_with_name_and_configuration.md)
  Load a reference object from a bundle.
- [ar_reference_object_load_with_name_and_configuration_f](./ar_reference_object_load_with_name_and_configuration_f.md)
  Load a reference object from a bundle.
- [ar_reference_object_load_from_url](./ar_reference_object_load_from_url.md)
  Load a reference object from a URL.
- [ar_reference_object_load_from_url_f](./ar_reference_object_load_from_url_f.md)
  Load a reference object from a URL.
- [ar_reference_object_load_with_name](./ar_reference_object_load_with_name.md)
  Load a reference object from a bundle.
- [ar_reference_object_load_with_name_f](./ar_reference_object_load_with_name_f.md)
  Load a reference object from a bundle.
- [ar_reference_objects_add_object](./ar_reference_objects_add_object.md)
  Add a reference object to a collection.
- [ar_reference_objects_add_objects](./ar_reference_objects_add_objects.md)
  Add reference objects to a collection.
- [ar_reference_objects_create](./ar_reference_objects_create.md)
  Create an empty collection of reference objects.
- [ar_reference_objects_enumerate_objects](./ar_reference_objects_enumerate_objects.md)
  Enumerates a collection of reference objects.
- [ar_reference_objects_enumerate_objects_f](./ar_reference_objects_enumerate_objects_f.md)
  Enumerates a collection of reference objects using a function.
- [ar_reference_objects_get_count](./ar_reference_objects_get_count.md)
  Get the count of reference objects in the collection.
### Strings
- [ar_strings_enumerator_function_t](./ar_strings_enumerator_function_t.md)
  Function for enumerating a collection of strings.
- [ar_strings_enumerator_t](./ar_strings_enumerator_t.md)
  Handler for enumerating a collection of strings.
- [ar_strings_t](./ar_strings_t.md)
  A collection of strings.
- [ar_strings_enumerate_strings](./ar_strings_enumerate_strings.md)
  Enumerate a collection of strings.
- [ar_strings_enumerate_strings_f](./ar_strings_enumerate_strings_f.md)
  Enumerates a collection of strings using a function.
- [ar_strings_get_count](./ar_strings_get_count.md)
  Returns the number of strings in this collection.
### Objective-C compatibility
- [ARKit Functions](./arkit-functions.md)
- [ARKit Data Types](./arkit-data-types.md)
- [Objective-C compatibility](./objective-c-compatibility.md)
### Errors
- [ar_error_t](./ar_error_t.md)
  An error reported by ARKit.
- [ar_error_code_t](./ar_error_code_t.md)
  Codes that identify errors in ARKit.
- [ar_error_domain](./ar_error_domain.md)
  A string that indicates the error domain in Core Foundation.
- [ar_error_get_error_code](./ar_error_get_error_code.md)
  Gets the error code associated with an error.
- [ar_error_copy_cf_error](./ar_error_copy_cf_error.md)
  Copies a reference to a Core Foundation error object that represents the specified ARKit error.
- [AR_EXTERN_C_BEGIN](./ar_extern_c_begin.md)
- [AR_EXTERN_C_END](./ar_extern_c_end.md)

## See Also

### Related Documentation
- [Setting up access to ARKit data](../visionOS/setting-up-access-to-arkit-data.md)
  Check whether your app can use ARKit and respect people’s privacy.
- [ARKit in iOS](./arkit-in-ios.md)
  Integrate iOS device camera and motion features to produce augmented reality experiences in your app or game.


---

*[View on Apple Developer](https://developer.apple.com/documentation/arkit/arkit-in-visionos-c-api)*
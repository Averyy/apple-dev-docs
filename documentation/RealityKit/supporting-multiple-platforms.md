# Supporting multiple platforms

**Framework**: RealityKit  
**Role**: Sample Code  
**Download**: [SpatialDataVisualizer.zip](https://docs-assets.developer.apple.com/published/097346e2395e/SpatialDataVisualizer.zip)

Share a single RealityKit visualization across Apple platforms by adapting gestures, input, and data loading to each platform’s strengths.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+
- Xcode 27.0+

## Overview

RealityKit and SwiftUI exist on all Apple platforms, making it straightforward to create visualizations that work everywhere, while factoring in each platform’s strengths and constraints:

- visionOS offers 3D gesture input and spatial depth
- macOS delivers the highest sustained performance
- iOS and iPadOS bring reach and portability
- tvOS asks for a remote-first interaction model

Shipping the same visualization for all platforms is a matter of factoring the input surface and adapting the workload rather than rewriting the app per platform. The sample includes a shared presentation abstraction plus targeted platform branches. Adaptive performance, modifying the amount of work the sample performs, allows the runtime to adapt to every individual device at runtime. The result is one codebase that scales content to the device running it.

## Create a presentation protocol

To mediate between system APIs and data visualization, the sample defines a `Presentation` protocol. This protocol provides sample’s model representing the data, a representative “hero” transform for showcasing the content, and methods for animation and frame updates.

```swift
/// A template that displays and manipulates a model so a viewer can inspect it.
@MainActor
protocol Presentation: AnyObject {
    /// The model to present.
    var model: ModelEntity { get }
    /// A default scale, position, and rotation that showcases the presented model.
    var heroTransform: Transform { get }

    /// Animates the model.
    func animate(_ isAnimating: Bool)

    /// Updates the model's contents. The presentation system calls this on every frame.
    func update(presentationSystemComponent: PresentationSystemComponent)
}
```

This protocol lets the sample app’s presentation communicate animation state that a person causes with their interaction, and receive frame rate information through the `PresentationSystemComponent`. The component provides feedback about rendering performance, which the sample app uses to adaptively load or hide data.

## Setup the reality view

The sample app’s `PresentationView` hosts a `Presentation` model and contains the [`RealityView`](./realityview.md) visualization and gesture handling. The `PresentationView` maps multiple platform input styles to presentation behaviors.

On visionOS, the sample places data in front of the user at the initial hero transform position. On other platforms, it places the model in the default position at the origin of the `RealityView`.

```swift
    RealityView { content in
        #if os(visionOS)
        let headAnchorEntity = AnchorEntity(.head)

        headAnchorEntity.anchoring.trackingMode = .once

        content.add(headAnchorEntity)

        headAnchorEntity.addChild(presentation.model)
        #else
        content.add(presentation.model)
        #endif

        presentation.model.transform = presentation.heroTransform
    }
```

This conditional compilation places the content in the most appropriate location for each platform while using the same underlying presentation model.

## Handle animation gestures

All platforms handle animation toggling in the same way using `LongPressGesture`. A person taps and holds or pinches and holds to toggle data animation.

```swift
    var animate: some Gesture {
        LongPressGesture()
            .onEnded { _ in
                animating.toggle()

                presentation.animate(animating)
            }
    }
```

This consistent gesture works across all platforms, providing a unified interaction model for the sample’s visualization.

## Implement drag gestures

The sample handles drag gestures differently between visionOS and other platforms. On visionOS, a drag translates the model in 3D space. On iOS, iPadOS, and macOS drags map to trackball-style rotations across the x and y axes.

```swift
    var drag: some Gesture {
    #if os(visionOS)
        // On visionOS, target the drag gesture to any entity.
        DragGesture()
            .targetedToAnyEntity()
            .onChanged { value in
                if originalPosition == nil {
                    originalPosition = presentation.model.position
                }
                
                if let originalPosition {
                    // Translate the model's position based on the 3D `translation3D` value that
                    // `DragGesture.Value` exposes on visionOS.
                    presentation.model.position = originalPosition + value.convert(value.translation3D * 2, from: .global, to: .scene)
                }
            }
            .onEnded { _ in
                originalPosition = nil
            }
        #else
        DragGesture()
            .onChanged { value in
                if originalOrientation == nil {
                    originalOrientation = presentation.model.orientation
                }

                // On iOS, iPadOS, and macOS, the view interprets drag gestures as model rotations. It
                // transforms the 2D drag translation into a 3D rotation in a virtual trackball fashion.
                if let originalOrientation {
                    let distance = (value.translation.width.magnitudeSquared + value.translation.height.magnitudeSquared).squareRoot()
                    let axis = SIMD3<Float>(x: Float(value.translation.height),
                                            y: Float(value.translation.width),
                                            z: Float(0.0))
                    let rotation = simd_quatf(angle: Float(distance / 200.0), axis: normalize(axis))

                    presentation.model.orientation = rotation * originalOrientation
                }
            }
            .onEnded { _ in
                originalOrientation = nil
            }
        #endif
    }
```

This platform-specific handling makes gestures feel natural on each device while maintaining the same underlying data model.

## Implement rotation gestures

Rotation gestures also differ between visionOS and other platforms. On visionOS, the rotation gesture provides full 3D rotation of the model, while on iOS, iPadOS, and macOS the built-in rotation gesture provides a single axis of rotation that maps to the z-axis. Drag-based rotation provides rotation the x an y axes parallel to the screen. The combined gestures allow full axial rotation of the rendered star data.

```swift
    var rotate: some Gesture {
        #if os(visionOS)
        // On visionOS, target the rotation gesture to any entity.
        RotateGesture3D()
            .targetedToAnyEntity()
            .onChanged { value in
                if originalOrientation == nil {
                    originalOrientation = presentation.model.orientation
                }
                
                if let originalOrientation {
                    // Translate the 3D rotation angle from a SwiftUI orientation to a RealityKit orientation.
                    let rotation = value.rotation
                    let flippedRotation = Rotation3D(angle: rotation.angle,
                                                     axis: RotationAxis3D(x: -rotation.axis.x,
                                                                          y: rotation.axis.y,
                                                                          z: -rotation.axis.z))
                    presentation.model.orientation = simd_quatf(flippedRotation) * originalOrientation
                }
            }
            .onEnded { _ in
                originalOrientation = nil
            }
        #else
        RotateGesture()
            .onChanged { angle in
                if originalOrientation == nil {
                    originalOrientation = presentation.model.orientation
                }

                // Apply the `2D` SwiftUI rotation about the z-axis to the model.
                if let originalOrientation {
                    let axis = SIMD3<Float>(x: 0, y: 0, z: -1)
                    let rotation = simd_quatf(angle: Float(angle.rotation.radians), axis: normalize(axis))
                    
                    presentation.model.orientation = rotation * originalOrientation
                }
            }
            .onEnded { _ in
                originalOrientation = nil
            }
        #endif
    }
```

The coordinate system transformation on visionOS makes rotations feel natural in 3D space, while the 2D rotation on other platforms provides intuitive control with standard gestures.

## Add magnification support

While viewing star data in the sample, magnifying the model allows a person to resize it for better viewing or to move entirely inside the rendered data to see star culsters up close. Magnification takes advantage of the built-in `MagnifyGesture`, providing the same behavior on all non-tvOS platforms.

```swift
    var magnify: some Gesture {
        MagnifyGesture()
            .targetedToAnyEntity()
            .onChanged { gesture in
                if originalScale == nil {
                    originalScale = presentation.model.scale
                }
                
                if let originalScale {
                    // Apply the gesture magnification value directly to the model scale.
                    let magnify = gesture.gestureValue.magnification
                    let magnify3D = originalScale * SIMD3<Float>(repeating: Float(magnify))

                    presentation.model.setScale(magnify3D, relativeTo: nil)
                }
            }
            .onEnded { _ in
                originalScale = nil
            }
    }
```

Because the sample applies rotation and magnification as simultaneous gestures, a two-handed pinch on visionOS rotates and scales the model at once.

```swift
.simultaneousGesture(rotate)
.simultaneousGesture(magnify)
```

This natural combination of gestures provides powerful manipulation capabilities with minimal code.

## Implement hero transform toggle

The hero toggle double-tap implementation differs by using `SpatialTapGesture` on visionOS and a `TapGesture` on other platforms:

```swift
    var heroToggle: some Gesture {
        #if os(visionOS)
        SpatialTapGesture(count: 2)
            .onEnded { _ in
                presentation.model.move(to: presentation.heroTransform,
                                        relativeTo: presentation.model.parent,
                                        duration: 3,
                                        timingFunction: .easeInOut)
            }
        #else
        TapGesture(count: 2)
            .onEnded { _ in
                presentation.model.move(to: presentation.heroTransform,
                                        relativeTo: presentation.model.parent,
                                        duration: 3,
                                        timingFunction: .easeInOut)
            }
        #endif // os(visionOS)
    }
```

This gesture returns the model to its showcase position with a smooth animation, helping people reorient themselves after exploring the model.

## Support tvOS interaction

Because tvOS is the only platform with an indirect interaction method, the Siri Remote, you provide most of its implementation differently. The implementation lives on the enclosing `VStack`. Make the `VStack` focusable so it can receive remote input. The `onMoveCommand()` callback implements an incremental trackball rotation method, and the tvOS implementation also overrides the Play/Pause button on a Siri Remote to toggle animation with `onPlayPauseCommand()`.

```swift
    var body: some View {
        VStack {
            RealityView { content in
                ...
            }
        }
        #if os(tvOS)
        // Support rotation on tvOS.
        .focusable()
        .onMoveCommand { direction in
            // Map the move command directions to rotations about the x or y axis.
            let xRotation: Float = (direction == .up) ? -1 : (direction == .down) ? 1 : 0
            let yRotation: Float = (direction == .left) ? -1 : (direction == .right) ? 1 : 0
            let axis = SIMD3<Float>(x: xRotation, y: yRotation, z: 0)
            let fifteenDegrees = Float.pi / 12.0
            let rotation = simd_quatf(angle: fifteenDegrees, axis: normalize(axis)) * presentation.model.orientation
            var rotatedTransform = presentation.model.transform

            rotatedTransform.rotation = rotation

            presentation.model.move(to: rotatedTransform,
                                    relativeTo: presentation.model.parent,
                                    duration: 0.5,
                                    timingFunction: .easeInOut)
        }
        // Support animation on tvOS by pressing the Pause/Play button on a Siri Remote.
        .onPlayPauseCommand {
            animating.toggle()

            presentation.animate(animating)
        }
        ...
    }
```

This implementation provides smooth, incremental rotation using the remote’s directional pad and convenient animation control with the Play/Pause button on a Siri Remote.

## Support adaptive performance

The adaptive system maintains smooth performance across all platforms while showing as much data as each device supports. The `PresentationSystem` is a RealityKit system that reads frame rate information from [`SceneUpdateContext`](./sceneupdatecontext.md) to indicate high or low frame rates. The presented content can add or hide data models to maintain a usable frame rate while presenting the most possible data on different platforms and varying CPU loads:

- If any system sustains a frame rate near 60 fps for many frames, the `Presentation` model can supply additional visualization data.
- If the frame rate drops to 45 fps or lower for many frames, the presentation removes or hides model data to recover performance.

```swift
    private static let lowFrameRateThreshold = 45.0
    private static let highFrameRateThreshold = 59.0
    private static let lowFrameRateWindow = 5
    private static let highFrameRateWindow = 10

    ...

    func update(context: SceneUpdateContext) {
        let fps = 1.0 / context.deltaTime

        // Identify and count repeated instances of high and low frame rates.
        // Reset the count when the frame rate returns to typical values.
        lowFrameRateCount = (fps < Self.lowFrameRateThreshold) ? lowFrameRateCount + 1 : 0
        highFrameRateCount = (fps > Self.highFrameRateThreshold) ? highFrameRateCount + 1 : 0

        let lowFrameRate = lowFrameRateCount > Self.lowFrameRateWindow
        let highFrameRate = highFrameRateCount > Self.highFrameRateWindow

        for entity in context.entities(
            matching: Self.query,
            updatingSystemWhen: .rendering
        ) {
            if let presentationSystemComponent = entity.components[PresentationSystemComponent.self] {
                // Notify the presentation when the system observes high or low frame-rate counts.
                // React more quickly to low frame-rate adjustments.
                presentationSystemComponent.lowFrameRate = lowFrameRate
                presentationSystemComponent.highFrameRate = highFrameRate

                presentationSystemComponent.presentation?.update(presentationSystemComponent: presentationSystemComponent)
            }
        }
    }
```

The system provides frame rate information to the presentation through the `PresentationSystemComponent`, which references the presentation weakly to avoid a retain cycle with the model entity:

```swift
final class PresentationSystemComponent: Component {
    weak var presentation: (any Presentation)?
    fileprivate(set) var lowFrameRate = false
    fileprivate(set) var highFrameRate = false
    var isUpdating = false

    init(presentation: any Presentation) {
        self.presentation = presentation
    }
}
```

The sample registers the `PresentationSystem` once, in the app’s initializer:

```swift
    init() {
        /// Register the presentation system during initialization ensuring it is only registered once.
        PresentationSystem.registerSystem()
    }
```

Each presentation attaches the `PresentationSystemComponent` to its model, which the `MilkyWay` presentation does in its initializer:

```swift
    init() {
        ...
        model.components.set(PresentationSystemComponent(presentation: self))
    }
```

The `PresentationSystemComponent` contains an `isUpdating` property that the `Presentation` sets when handling `PresentationSystem` frame notifications. Because the app handles high frame rate cases by loading data from disk, it offloads the work to a `Task` to avoid blocking the UI. The `Presentation` sets `isUpdating` to prevent duplicate asynchronous work while data loads, and clears it back to `false` at the end of the task.

```swift
    func update(presentationSystemComponent: PresentationSystemComponent) {
        if presentationSystemComponent.highFrameRate || presentationSystemComponent.lowFrameRate {
            if !presentationSystemComponent.isUpdating {
                presentationSystemComponent.isUpdating = true
                Task { [weak self, weak presentationSystemComponent] in
                    guard let self, let presentationSystemComponent else { return }

                    // Try adding or enabling a new submodel object if the frame rate is acceptable.
                    if presentationSystemComponent.highFrameRate {
                        ...
                        // Try loading a new submodel from storage.
                        await self.loadSubModel(fileIndex: self.model.children.count)
                    }
                    ...

                    presentationSystemComponent.isUpdating = false
                }
            }
        }
    }
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/supporting-multiple-platforms)*
# locationHeadingAnchor(manager:isEnabled:)

**Framework**: SwiftUI  
**Kind**: method  
**Role**: Instance Method

Specifies this view as the reference body for the location manager’s heading calculations.

**Availability**:
- iOS 27.2+
- iPadOS 27.2+

## Declaration

```swift
nonisolated
func locationHeadingAnchor(manager: CLLocationManager, isEnabled: Bool = true) -> some View
```

## Discussion

```swift
@State private var locationManager = CLLocationManager()

var body: some View {
    MyView()
        .locationHeadingAnchor(manager: locationManager)
}
```

If more than one view specifies itself as the body of the same manager, the most recent one to do so becomes the body. Once a view stops being the body, whether because it disappeared or because `isEnabled` became `false`, the manager has no body until some view specifies one again.

Use `isEnabled` to pick between views which are all on screen. For example, a map might anchor headings to a puck, except while navigating, when it anchors them to a vehicle icon instead:

```swift
ZStack {
    Puck()
        .locationHeadingAnchor(manager: locationManager,
                               isEnabled: !isNavigating)
    VehicleIcon()
        .locationHeadingAnchor(manager: locationManager,
                               isEnabled: isNavigating)
}
```

## Parameters

- `manager`: The location manager to specify this view as the body of.
- `isEnabled`: Whether this view should be the manager’s body.

## See Also

### Getting location information
- [struct LocationButton](../../CoreLocationUI/locationbutton.md)
  A SwiftUI button that grants one-time location authorization.
- [struct Map](../../MapKit/map.md)
  A view that displays an embedded map interface.
- [func deviceMotionAnchor(manager: CMMotionManager, isEnabled: Bool) -> some View](./devicemotionanchor%28manager,isenabled%29.md)
  Specifies this view as the reference body for the motion manager’s device-motion calculations.
- [func nearbyInteractionOriginAnchor(session: NISession, isEnabled: Bool) -> some View](./nearbyinteractionoriginanchor%28session,isenabled%29.md)
  Specifies this view as the reference body for the nearby interaction session’s angle calculations.
- [func mapStyle(MapStyle) -> some View](./mapstyle%28_%29.md)
  Specifies the map style to be used.
- [func mapScope(Namespace.ID) -> some View](./mapscope%28_%29.md)
  Creates a mapScope that SwiftUI uses to connect map controls to an associated map.
- [func mapFeatureSelectionDisabled((MapFeature) -> Bool) -> some View](./mapfeatureselectiondisabled%28_%29.md)
  Specifies which map features should have selection disabled.
- [func mapFeatureSelectionAccessory(MapItemDetailSelectionAccessoryStyle?) -> some View](./mapfeatureselectionaccessory%28_%29.md)
  Specifies the selection accessory to display for a `MapFeature`
- [func mapFeatureSelectionContent(content: (MapFeature) -> some MapContent) -> some View](./mapfeatureselectioncontent%28content%29.md)
  Specifies a custom presentation for the currently selected feature.
- [func mapControls(() -> some View) -> some View](./mapcontrols%28_%29.md)
  Configures all `Map` views in the associated environment to have standard size and position controls
- [func mapControlVisibility(Visibility) -> some View](./mapcontrolvisibility%28_%29.md)
  Configures all Map controls in the environment to have the specified visibility
- [func mapCameraKeyframeAnimator(trigger: some Equatable, keyframes: (MapCamera) -> some Keyframes<MapCamera>) -> some View](./mapcamerakeyframeanimator%28trigger,keyframes%29.md)
  Uses the given keyframes to animate the camera of a `Map` when the given trigger value changes.
- [func lookAroundViewer(isPresented: Binding<Bool>, scene: Binding<MKLookAroundScene?>, allowsNavigation: Bool, showsRoadLabels: Bool, pointsOfInterest: PointOfInterestCategories, onDismiss: (() -> Void)?) -> some View](./lookaroundviewer%28ispresented,scene,allowsnavigation,showsroadlabels,pointsofinterest,ondismiss%29.md)
- [func lookAroundViewer(isPresented: Binding<Bool>, initialScene: MKLookAroundScene?, allowsNavigation: Bool, showsRoadLabels: Bool, pointsOfInterest: PointOfInterestCategories, onDismiss: (() -> Void)?) -> some View](./lookaroundviewer%28ispresented,initialscene,allowsnavigation,showsroadlabels,pointsofinterest,ondismiss%29.md)
- [func onMapCameraChange(frequency:_:)](./onmapcamerachange%28frequency,_%29.md)
  Performs an action when Map camera framing changes


---

*[View on Apple Developer](https://developer.apple.com/documentation/swiftui/view/locationheadinganchor(manager:isenabled:))*
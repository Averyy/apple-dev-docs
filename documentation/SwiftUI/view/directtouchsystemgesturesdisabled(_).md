# directTouchSystemGesturesDisabled(_:)

**Framework**: SwiftUI  
**Kind**: method  
**Role**: Instance Method

Disables direct-touch system gestures.

**Availability**:
- Mac Catalyst 27.3+
- macOS 27.3+

## Declaration

```swift
@MainActor
@preconcurrency func directTouchSystemGesturesDisabled(_ prefersDisabled: Bool = true) -> some View
```

## Discussion

On a Mac display that accepts direct touch, such as an iPad running Sidecar, multi-touch system gestures can take precedence over gestures in your app. Use this modifier when your app recognizes several simultaneous touches that the system would otherwise consume.

The following mixer shows a row of faders, each of which a person can drag at the same time. Three simultaneous drags would otherwise begin a system gesture, so the mixer disables system gestures that require three or more touches:

```swift
struct MixerView: View {
    @Binding var channels: [Channel]

    var body: some View {
        HStack {
            ForEach($channels) { $channel in
                FaderView(level: $channel.level)
            }
        }
        .directTouchSystemGesturesDisabled()
    }
}
```

Pass `false` to allow system gestures again, such as while your app presents UI that doesn’t require multi-touch gestures:

```swift
.directTouchSystemGesturesDisabled(false)
```

Although you apply this modifier to a view, it affects the window that contains the view: if any view in a window disables system gestures, they’re disabled throughout that window. A descendant can’t allow system gestures that an ancestor disables or vice versa.

This modifier has no effect on indirect gestures, such as those a person performs on a trackpad.

> **Note**: You can indicate a preference with this modifier, but the system might or might not be able to honor that preference.

## Parameters

- `prefersDisabled`: A Boolean value that indicates whether to disable multitouch system gestures.

## See Also

### Taps and gestures
- [func onTapGesture(count: Int, perform: () -> Void) -> some View](./ontapgesture%28count,perform%29.md)
  Adds an action to perform when this view recognizes a tap gesture.
- [func onTapGesture(count: Int, coordinateSpace: some CoordinateSpaceProtocol, inputKinds: GestureInputKinds, perform: (CGPoint) -> Void) -> some View](./ontapgesture%28count,coordinatespace,inputkinds,perform%29.md)
  Adds an action to perform when this view recognizes a tap gesture, and provides the action with the location of the interaction.
- [func onLongPressGesture(minimumDuration: Double, maximumDistance: CGFloat, perform: () -> Void, onPressingChanged: ((Bool) -> Void)?) -> some View](./onlongpressgesture%28minimumduration,maximumdistance,perform,onpressingchanged%29.md)
  Adds an action to perform when this view recognizes a long press gesture.
- [func onLongPressGesture(minimumDuration: Double, maximumDistance: CGFloat, inputKinds: GestureInputKinds, perform: () -> Void, onPressingChanged: ((Bool) -> Void)?) -> some View](./onlongpressgesture%28minimumduration,maximumdistance,inputkinds,perform,onpressingchanged%29.md)
  Adds an action to perform when this view recognizes a long press gesture.
- [func onLongPressGesture(minimumDuration: Double, perform: () -> Void, onPressingChanged: ((Bool) -> Void)?) -> some View](./onlongpressgesture%28minimumduration,perform,onpressingchanged%29.md)
  Adds an action to perform when this view recognizes a long press gesture.
- [func onLongTouchGesture(minimumDuration: Double, perform: () -> Void, onTouchingChanged: ((Bool) -> Void)?) -> some View](./onlongtouchgesture%28minimumduration,perform,ontouchingchanged%29.md)
  Adds an action to perform when this view recognizes a remote long touch gesture. A long touch gesture is when the finger is on the remote touch surface without actually pressing.
- [func gesture(_:)](./gesture%28_%29.md)
  Attaches an [`NSGestureRecognizerRepresentable`](../nsgesturerecognizerrepresentable.md) to the view.
- [func gesture<T>(T, isEnabled: Bool) -> some View](./gesture%28_,isenabled%29.md)
  Attaches a gesture to the view with a lower precedence than gestures defined by the view.
- [func gesture<T>(T, name: String, isEnabled: Bool) -> some View](./gesture%28_,name,isenabled%29.md)
  Attaches a gesture to the view with a lower precedence than gestures defined by the view.
- [func gesture<T>(T, including: GestureMask) -> some View](./gesture%28_,including%29.md)
  Attaches a gesture to the view with a lower precedence than gestures defined by the view.
- [func highPriorityGesture<T>(T, including: GestureMask) -> some View](./highprioritygesture%28_,including%29.md)
  Attaches a gesture to the view with a higher precedence than gestures defined by the view.
- [func highPriorityGesture<T>(T, isEnabled: Bool) -> some View](./highprioritygesture%28_,isenabled%29.md)
  Attaches a gesture to the view with a higher precedence than gestures defined by the view.
- [func highPriorityGesture<T>(T, name: String, isEnabled: Bool) -> some View](./highprioritygesture%28_,name,isenabled%29.md)
  Attaches a gesture to the view with a higher precedence than gestures defined by the view.
- [func simultaneousGesture<T>(T, including: GestureMask) -> some View](./simultaneousgesture%28_,including%29.md)
  Attaches a gesture to the view to process simultaneously with gestures defined by the view.
- [func simultaneousGesture<T>(T, isEnabled: Bool) -> some View](./simultaneousgesture%28_,isenabled%29.md)
  Attaches a gesture to the view to process simultaneously with gestures defined by the view.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swiftui/view/directtouchsystemgesturesdisabled(_:))*
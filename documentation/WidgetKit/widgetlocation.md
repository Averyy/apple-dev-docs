# WidgetLocation

**Framework**: WidgetKit  
**Kind**: struct  
**Role**: Structure

Values that indicate different widget locations.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+
- Mac Catalyst 17.0+
- watchOS 26.0+

## Declaration

```swift
struct WidgetLocation
```

## Mentions

- [Preparing widgets for additional platforms, contexts, and appearances](./preparing-widgets-for-additional-contexts-and-appearances.md)

## Topics

### Specifying a location style
- [static let carPlay: WidgetLocation](./widgetlocation/carplay.md)
  The CarPlay location for a widget.
- [static let iPhoneWidgetsOnMac: WidgetLocation](./widgetlocation/iphonewidgetsonmac.md)
  The widget originates from another device and appears on the Mac.
- [static let homeScreen: WidgetLocation](./widgetlocation/homescreen.md)
  The widget appears on the Home Screen or in Today View.
- [static let lockScreen: WidgetLocation](./widgetlocation/lockscreen.md)
  The widget appears on the Lock Screen.
- [static let smartStack: WidgetLocation](./widgetlocation/smartstack.md)
- [static let standBy: WidgetLocation](./widgetlocation/standby.md)
  The widget appears in StandBy.
- [static let watchFace: WidgetLocation](./widgetlocation/watchface.md)

## Relationships

### Conforms To
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Layout and presentation
- [Supporting additional widget sizes](./supporting-additional-widget-sizes.md)
  Offer widgets in additional contexts by adding support for various widget sizes.
- [Displaying the right widget background](./displaying-the-right-widget-background.md)
  Group your widget’s background views and mark them as removable to ensure your widget appears correctly for each context and platform.
- [Optimizing your widget for accented rendering mode and Liquid Glass](./optimizing-your-widget-for-accented-rendering-mode-and-liquid-glass.md)
  Make your widget feel at home on Apple platforms and Liquid Glass by using accented rendering mode.
- [Adding StandBy and CarPlay support to your widget](./adding-standby-and-carplay-support-to-your-widget.md)
  Ensure that your small system family widget works well in StandBy and CarPlay.
- [struct WidgetRenderingMode](./widgetrenderingmode.md)
  Constants that indicate the rendering mode for a widget.
- [struct WidgetAccentedRenderingMode](./widgetaccentedrenderingmode.md)
  Constants that indicate the rendering mode for an `Image` in when displayed in a widget in [`accented`](./widgetrenderingmode/accented.md) mode.
- [struct AccessoryWidgetBackground](./accessorywidgetbackground.md)
  An adaptive background view that provides a standard appearance based on the the widget’s environment.
- [func widgetAccentable(Bool) -> some View\n](../SwiftUI/view/widgetaccentable%28_%29.md)
  Adds the view and all of its subviews to the accented group.
- [func widgetAccentedRenderingMode(WidgetAccentedRenderingMode?) -> some View\n](../SwiftUI/image/widgetaccentedrenderingmode%28_%29.md)
  Specifies the how to render an `Image` when using the `WidgetKit/WidgetRenderingMode/accented` mode.
- [var widgetRenderingMode: WidgetRenderingMode](../SwiftUI/environmentvalues/widgetrenderingmode.md)
  The widget’s rendering mode, based on where the system is displaying it.
- [var widgetContentMargins: EdgeInsets](../SwiftUI/environmentvalues/widgetcontentmargins.md)
  A property that identifies the content margins of a widget.
- [static let widget: ContainerBackgroundPlacement](../SwiftUI/containerbackgroundplacement/widget.md)
  The container background placement for a widget.
- [var showsWidgetContainerBackground: Bool](../SwiftUI/environmentvalues/showswidgetcontainerbackground.md)
  An environment variable that indicates whether the background of a widget appears.


---

*[View on Apple Developer](https://developer.apple.com/documentation/widgetkit/widgetlocation)*
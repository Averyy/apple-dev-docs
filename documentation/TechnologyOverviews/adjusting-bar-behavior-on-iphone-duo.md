# Adjusting bar behavior on iPhone Duo

**Framework**: Technology Overviews

Audit your app’s bars in each iPhone Duo pose, then manage where items appear so important actions stay visible and in predictable places.

## Overview

On iPhone Duo, the system presents toolbars, tab bars, and navigation controls together vertically on the side of the display in some poses. Controls appear on the vertical axis on the outer display and on the inner display in landscape orientation. In portrait orientation, the inner display keeps standard horizontal bars.

From top to bottom, the system places the Dynamic Island and status bar, your navigation and toolbar items, and then your tab bar items:

![An image of iPhone Duo showing the outer display, with bars presented vertically on the side of the display. The image has callouts that identify the Dynamic Island, the status bar, toolbar, and tab bar.](https://developer.apple.com/tutorials/images/com.apple.TechnologyOverviews/iphone-duo-vertical-bar-layout@2x.png)

The system arranges these controls for you, and the result works well for most apps. Horizontal bars compete with your content for vertical space, so the system presents bars vertically wherever it can. However, the system doesn’t know which actions are most important in your app or how your views work, so the automatic arrangement can cause problems, such as:

- An important action, like Compose in a mail app, moves into the overflow menu while less important items stay visible.
- In an editor, the toolbar items that people need to do their work are hidden while the tab bar stays fully visible.
- A control that has two states, like Select and its checkmark replacement, jumps between the bars on the horizontal axis and the vertical axis when its state changes.

To catch these problems, audit your app in each pose, and then use the techniques in this article where the default behavior doesn’t suit your app. Most apps need only a few adjustments.

The APIs in this article that control vertical presentation only change how bars appear on a device that presents them vertically. In SwiftUI, these are [`axisBehavior(_:)`](../SwiftUI/toolbarcontent/axisbehavior%28_%29.md), [`toolbarVerticalBehavior(_:)`](../SwiftUI/view/toolbarverticalbehavior%28_%29.md), and [`toolbarVerticalCompressionBehavior(_:)`](../SwiftUI/view/toolbarverticalcompressionbehavior%28_%29.md). In UIKit, they are [`axisBehavior`](../UIKit/uibarbuttonitem/axisbehavior-swift.property.md), [`preferredVerticalBarBehavior`](../UIKit/uiviewcontroller/preferredverticalbarbehavior.md), and [`verticalBarCompressionBehavior`](../UIKit/uinavigationitem/verticalbarcompressionbehavior.md). On other devices, they don’t affect your layout, so you can adopt them without device-specific code. Visibility priority, which also determines which toolbar items move into the overflow menu, is an exception. It applies on any device that shows a toolbar, so check the result there too.

For design guidance, see [Vertical controls](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo#Vertical-controls) in Human Interface Guidelines > [Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo).

### Audit your app in each pose

The system presents toolbar items and tab bar items vertically when you build your app with Xcode 27.1 or later and run it on the iPhone Duo simulator in Device Hub or on a physical device.

Check that each toolbar and tab bar item that isn’t text-only has both an icon and a title. A text-only item, or an item that uses a custom view, stays in horizontal bars and doesn’t move to the vertical controls by default. The icon lets the system choose the best representation for the context, and the title appears when the item moves into the overflow menu.

Then run your app in each of the following device poses and orientations, looking for places where the default behavior causes confusion, such as an important item moving into the overflow menu:

| Pose | Description |
| --- | --- |
| ![An illustration of iPhone Duo closed in portrait, showing the outer display.](https://developer.apple.com/tutorials/images/com.apple.TechnologyOverviews/iphone-duo-icon-closed-portrait@2x.png) | Closed in portrait, with the outer display facing the person. The vertical controls are on the same side as the camera. |
| ![An illustration of iPhone Duo closed in landscape with the camera on the left.](https://developer.apple.com/tutorials/images/com.apple.TechnologyOverviews/iphone-duo-icon-closed-landscape-left-camera@2x.png) | Closed in landscape, with the camera on the left. The vertical controls follow the camera, so they’re on the left. |
| ![An illustration of two iPhone Duo devices. The iPhone Duo in the top illustration is closed in landscape with the camera on the right, and the iPhone Duo in the bottom illustration is partially folded and standing on its edges like a tent.](https://developer.apple.com/tutorials/images/com.apple.TechnologyOverviews/iphone-duo-icon-closed-landscape-right-camera@2x.png) | Closed in landscape with the camera on the right, or folded like a tent, with the device partially open and standing on its edges. The vertical controls follow the camera, so they’re on the right. |
| ![An illustration of iPhone Duo partially open in landscape, and folded like a book.](https://developer.apple.com/tutorials/images/com.apple.TechnologyOverviews/iphone-duo-icon-open-folded-landscape@2x.png) | Folded in landscape, with the device partially open like a book. The vertical controls are on the right edge of the display. |
| ![An illustration of iPhone Duo fully open in landscape, with the inner display flat.](https://developer.apple.com/tutorials/images/com.apple.TechnologyOverviews/iphone-duo-icon-open-landscape@2x.png) | Opened in landscape, with the device fully open and the inner display flat. The vertical controls are on the right edge of the display. |
| ![An illustration of two iPhone Duo devices. The iPhone Duo in the top illustration is fully open in portrait with the inner display flat, and the iPhone Duo in the bottom illustration is partially folded in portrait and placed down in a seated position on a surface.](https://developer.apple.com/tutorials/images/com.apple.TechnologyOverviews/iphone-duo-icon-open-portrait@2x.png) | Opened in portrait or folded in portrait. There are no vertical controls in either pose. The bars stay horizontal. |

Use the techniques in the following sections to fix what you find, and test the result in each pose.

### Keep controls in place as their state changes

When a control switches between a title and an icon as its state changes, the system moves it between horizontal bars and the vertical axis. For example, a Select button shows a title, and a checkmark button replaces it to end selection. The Select button stays in horizontal bars, but the checkmark button moves to the vertical axis, so the control jumps from one to the other. This can make it harder for people to keep track of where the control is.

Controls that don’t depend on each other don’t have this problem. When a group has two buttons that have icons next to a title-only button, the icon buttons can move to the vertical axis while the title-only button stays in horizontal bars.

If an icon can represent both states, use icons so that the system can present the control vertically in both states. Otherwise, keep both states in horizontal bars by setting the item’s axis behavior, which defines whether the system can present it vertically:

- In SwiftUI, put both states in a [`ToolbarItem`](../SwiftUI/toolbaritem.md) that shows only one of them at a time, and apply [`axisBehavior(_:)`](../SwiftUI/toolbarcontent/axisbehavior%28_%29.md) with [`horizontalOnly`](../SwiftUI/toolbaritemaxisbehavior/horizontalonly.md) to the item.
- In UIKit, set [`axisBehavior`](../UIKit/uibarbuttonitem/axisbehavior-swift.property.md) to [`UIBarButtonItem.AxisBehavior.horizontalOnly`](../UIKit/uibarbuttonitem/axisbehavior-swift.enum/horizontalonly.md) on the bar button item for each state.

The following example keeps the Select and checkmark buttons in horizontal bars, and leaves the Share and Favorite buttons free to move to the vertical axis:

**SwiftUI**:

```swift
NavigationStack {
    List {
        Text("Record A")
    }
    .navigationTitle("Records")
    .toolbar {
        ToolbarItemGroup(placement: .topBarTrailing) {
            Button("Share", systemImage: "square.and.arrow.up") {
                // Share the record.
            }

            Button("Favorite", systemImage: "star") {
                // Favorite the record.
            }
        }

        ToolbarItem(placement: .topBarTrailing) {
            if isSelecting {
                Button("Done", systemImage: "checkmark") {
                    isSelecting = false
                }
            } else {
                Button("Select") {
                    isSelecting = true
                }
            }
        }
        .axisBehavior(.horizontalOnly)
    }
}
```

**UIKit**:

```swift
class RecordsViewController: UITableViewController {
    private let shareItem = UIBarButtonItem(
        title: "Share",
        image: UIImage(systemName: "square.and.arrow.up"),
        primaryAction: UIAction { _ in
            // Share the record.
        })

    private let favoriteItem = UIBarButtonItem(
        title: "Favorite",
        image: UIImage(systemName: "star"),
        primaryAction: UIAction { _ in
            // Favorite the record.
        })

    private lazy var selectItem: UIBarButtonItem = {
        let item = UIBarButtonItem(
            title: "Select",
            primaryAction: UIAction { [weak self] _ in
                self?.isSelecting = true
            })
        item.axisBehavior = .horizontalOnly
        return item
    }()

    private lazy var doneItem: UIBarButtonItem = {
        let item = UIBarButtonItem(
            title: "Done",
            image: UIImage(systemName: "checkmark"),
            primaryAction: UIAction { [weak self] _ in
                self?.isSelecting = false
            })
        item.axisBehavior = .horizontalOnly
        return item
    }()

    private var isSelecting = false {
        didSet { updateBarItems() }
    }

    override func viewDidLoad() {
        super.viewDidLoad()
        title = "Records"
        updateBarItems()
    }

    private func updateBarItems() {
        navigationItem.trailingItemGroups = [
            UIBarButtonItemGroup(
                barButtonItems: [shareItem, favoriteItem],
                representativeItem: nil),
            UIBarButtonItemGroup(
                barButtonItems: [isSelecting ? doneItem : selectItem],
                representativeItem: nil)
        ]
    }
}
```

### Change which items overflow first

When there isn’t enough space for all of the toolbar items, the system moves items into the overflow menu, from the bottom to the top of the vertical controls. The default order doesn’t consider importance, so it can move frequently used actions, such as Compose in a mail app, or items that convey status, such as a badge, into the overflow menu before less important items. The system never moves its Back button, or a Close button that you place in the cancellation position, into the overflow menu. To keep another item visible, such as a Done button, place it with [`topBarPinnedTrailing`](../SwiftUI/toolbaritemplacement/topbarpinnedtrailing.md) in SwiftUI or [`pinnedTrailingGroup`](../UIKit/uinavigationitem/pinnedtrailinggroup.md) in UIKit.

To keep the items that matter most visible, give them a high visibility priority. In SwiftUI, apply [`visibilityPriority(_:)`](../SwiftUI/toolbarcontent/visibilitypriority%28_%29.md) with [`high`](../SwiftUI/toolbaritemvisibilitypriority/high.md) to a group or to an individual toolbar item. In UIKit, set the [`visibilityPriority`](../UIKit/uibarbuttonitem/visibilitypriority.md) property of a bar button item to [`high`](../UIKit/uibarbuttonitemvisibilitypriority/high.md). If your app has its own navigation controls, such as Back and Forward buttons in a custom flow, give them a high priority so they stay visible like the system’s. The priority applies on any device that shows a toolbar, not only on iPhone Duo.

Instead of creating your own menu for additional actions, add them to the system overflow menu, using [`ToolbarOverflowMenu`](../SwiftUI/toolbaroverflowmenu.md) in SwiftUI or [`additionalOverflowItems`](../UIKit/uinavigationitem/additionaloverflowitems.md) in UIKit. When the system moves a menu you create into the overflow menu, it becomes a submenu. To avoid confusion with the overflow button, don’t use the ellipsis symbol for any toolbar item. The following example keeps Compose visible longer than the other actions and adds a command to the system overflow menu:

**SwiftUI**:

```swift
NavigationStack {
    List {
        Text("Message A")
    }
    .navigationTitle("Inbox")
    .toolbar {
        ToolbarItemGroup(placement: .topBarTrailing) {
            Button("Print", systemImage: "printer") {
                // Print the message.
            }
            Button("Archive", systemImage: "archivebox") {
                // Archive the message.
            }
        }

        ToolbarItem(placement: .bottomBar) {
            Button("Compose", systemImage: "square.and.pencil") {
                // Compose a message.
            }
        }
        .visibilityPriority(.high)

        ToolbarOverflowMenu {
            Button("Mark as Read", systemImage: "envelope.open") {
                // Mark the message as read.
            }
        }
    }
}
```

**UIKit**:

```swift
class InboxViewController: UITableViewController {
    override func viewDidLoad() {
        super.viewDidLoad()
        title = "Inbox"

        let printItem = UIBarButtonItem(
            title: "Print",
            image: UIImage(systemName: "printer"),
            primaryAction: UIAction { _ in
                // Print the message.
            })
        let archiveItem = UIBarButtonItem(
            title: "Archive",
            image: UIImage(systemName: "archivebox"),
            primaryAction: UIAction { _ in
                // Archive the message.
            })
        navigationItem.trailingItemGroups = [
            UIBarButtonItemGroup(
                barButtonItems: [printItem, archiveItem],
                representativeItem: nil)
        ]

        let composeItem = UIBarButtonItem(
            title: "Compose",
            image: UIImage(systemName: "square.and.pencil"),
            primaryAction: UIAction { _ in
                // Compose a message.
            })
        composeItem.visibilityPriority = .high
        toolbarItems = [composeItem]

        navigationItem.additionalOverflowItems = UIDeferredMenuElement { completion in
            completion([
                UIAction(title: "Mark as Read", image: UIImage(systemName: "envelope.open")) { _ in
                    // Mark the message as read.
                }
            ])
        }
    }
}
```

### Present custom views vertically

An item that uses a custom view stays in a horizontal bar, even when the other toolbar items move to the vertical axis. If the item’s content changes, it can also jump between a horizontal bar and the vertical axis. For example, a sync button that has an icon appears on the vertical axis, but when your app replaces it with a progress indicator, the item moves to a horizontal bar, away from where people expect to find it.

The system keeps these items in horizontal bars because it can’t tell whether their content suits vertical presentation. The system recognizes standard controls, such as a SwiftUI [`Button`](../SwiftUI/button.md) or [`Menu`](../SwiftUI/menu.md) that has a title and an icon. A custom view is an item whose content is a view that the system doesn’t recognize as a standard control. In SwiftUI, an example is a progress indicator. In UIKit, an example is a bar button item that you create with [`init(customView:)`](../UIKit/uibarbuttonitem/init%28customview%29.md).

If your custom view works in a vertical layout, you can keep the item in the vertical controls. Apply [`axisBehavior(_:)`](../SwiftUI/toolbarcontent/axisbehavior%28_%29.md) with [`verticalPreferred`](../SwiftUI/toolbaritemaxisbehavior/verticalpreferred.md) to the item in SwiftUI, or set [`axisBehavior`](../UIKit/uibarbuttonitem/axisbehavior-swift.property.md) to [`UIBarButtonItem.AxisBehavior.verticalPreferred`](../UIKit/uibarbuttonitem/axisbehavior-swift.enum/verticalpreferred.md) on the item that uses the custom view in UIKit. The system presents the item vertically only on a device that places controls on the side.

The following example keeps a sync item on the vertical axis while it shows a progress indicator:

**SwiftUI**:

```swift
NavigationStack {
    List {
        Text("Record A")
    }
    .navigationTitle("Records")
    .toolbar {
        ToolbarItem(placement: .topBarTrailing) {
            if isSyncing {
                ProgressView()
            } else {
                Button("Sync", systemImage: "arrow.triangle.2.circlepath") {
                    // Start syncing.
                }
            }
        }
        .axisBehavior(.verticalPreferred)
    }
}
```

**UIKit**:

```swift
class RecordsViewController: UITableViewController {
    private lazy var syncItem = UIBarButtonItem(
        title: "Sync",
        image: UIImage(systemName: "arrow.triangle.2.circlepath"),
        primaryAction: UIAction { [weak self] _ in
            self?.isSyncing = true
            // Start syncing, and set isSyncing to false when it finishes.
        })

    private lazy var progressItem: UIBarButtonItem = {
        let indicator = UIActivityIndicatorView(style: .medium)
        indicator.startAnimating()
        let item = UIBarButtonItem(customView: indicator)
        item.axisBehavior = .verticalPreferred
        return item
    }()

    var isSyncing = false {
        didSet {
            navigationItem.rightBarButtonItem = isSyncing ? progressItem : syncItem
        }
    }

    override func viewDidLoad() {
        super.viewDidLoad()
        title = "Records"
        navigationItem.rightBarButtonItem = syncItem
    }
}
```

### Choose which bar compresses first

When a view has both a tab bar and a toolbar and there isn’t enough space for both on the vertical axis, the system compresses the toolbar first by moving its items into the overflow menu. This keeps the tab bar and your app’s primary destinations reachable, which works well for navigation-focused views, such as a list of records.

In a task-oriented view, such as an editor, the toolbar items are the actions that people need to complete their work. The default behavior can move those actions into the overflow menu while the tab bar stays fully visible. To compress the tab bar first instead:

- In SwiftUI, apply [`toolbarVerticalCompressionBehavior(_:)`](../SwiftUI/view/toolbarverticalcompressionbehavior%28_%29.md) with [`prefersToolbarItems`](../SwiftUI/toolbarverticalcompressionbehavior/preferstoolbaritems.md) to the view.
- In UIKit, set the [`verticalBarCompressionBehavior`](../UIKit/uinavigationitem/verticalbarcompressionbehavior.md) property of the view controller’s navigation item to [`UIVerticalBarCompressionBehavior.prefersBarItems`](../UIKit/uiverticalbarcompressionbehavior/prefersbaritems.md).

On a device that doesn’t place controls on the vertical axis, the setting has no effect. The following example keeps the toolbar items of a note editor visible when space is limited:

**SwiftUI**:

```swift
TabView {
    Tab("Notes", systemImage: "note.text") {
        NavigationStack {
            NoteEditor()
                .toolbar {
                    ToolbarItemGroup(placement: .bottomBar) {
                        // Editing actions.
                    }
                }
                .toolbarVerticalCompressionBehavior(.prefersToolbarItems)
        }
    }
    // Additional tabs.
}
```

**UIKit**:

```swift
// Embed the editor in a navigation controller in a tab of a UITabBarController.
class NoteEditorViewController: UIViewController {
    override func viewDidLoad() {
        super.viewDidLoad()
        toolbarItems = [
            // Editing actions.
        ]
        navigationItem.verticalBarCompressionBehavior = .prefersBarItems
    }

    override func viewWillAppear(_ animated: Bool) {
        super.viewWillAppear(animated)
        navigationController?.setToolbarHidden(false, animated: animated)
    }
}
```

The following images compare the two behaviors when space is limited. When the view prefers the tab bar, which matches the default automatic behavior, the toolbar moves most of its items into the overflow menu and the tab bar stays fully visible. When the view prefers toolbar items, the toolbar keeps more of its items and the tab bar compresses to a single button for the selected tab.

**Prefers tab bar**:

![A screenshot of an app on iPhone Duo with vertical controls on the side: a toolbar that shows a Back button and an overflow menu button, and a tab bar that shows four tabs.](https://developer.apple.com/tutorials/images/com.apple.TechnologyOverviews/iphone-duo-compact-layout-tab-bar@2x.png)

**Prefers toolbar items**:

![A screenshot of an app on iPhone Duo with controls on the vertical axis: a toolbar that shows a Back button and three toolbar items, and a tab bar compressed to a single button for the selected tab.](https://developer.apple.com/tutorials/images/com.apple.TechnologyOverviews/iphone-duo-compact-layout-toolbar@2x.png)

### Turn off vertical presentation

The system presents bars on the vertical axis wherever it supports them. In some views, such as a full-width, single-page layout or a sheet whose only control is a Close button, bars on the vertical axis take up width even though the view has few controls to show. Turning off vertical presentation gives that width back to your content. Use this sparingly, only for views where the design doesn’t need bars on the vertical axis. Make this choice once for a view, rather than turning vertical presentation on and off as the view’s state changes.

To turn off vertical presentation for a view, apply [`toolbarVerticalBehavior(_:)`](../SwiftUI/view/toolbarverticalbehavior%28_%29.md) with [`disabled`](../SwiftUI/toolbarverticalbehavior/disabled.md) in SwiftUI. In UIKit, override [`preferredVerticalBarBehavior`](../UIKit/uiviewcontroller/preferredverticalbarbehavior.md) in your view controller and return [`UIVerticalBarBehavior.disabled`](../UIKit/uiverticalbarbehavior/disabled.md). The system presents items in horizontal bars while vertical presentation is disabled. The following example turns off vertical presentation for a short sheet that has only a Close button:

**SwiftUI**:

```swift
// Attach to the view that presents the help sheet.
.sheet(isPresented: $isShowingHelp) {
    NavigationStack {
        HelpView()
            .toolbar {
                ToolbarItem(placement: .cancellationAction) {
                    Button("Close", systemImage: "xmark") {
                        isShowingHelp = false
                    }
                }
            }
            .toolbarVerticalBehavior(.disabled)
    }
    .presentationDetents([.medium])
}
```

**UIKit**:

```swift
class HelpViewController: UIViewController {
    override var preferredVerticalBarBehavior: UIVerticalBarBehavior {
        .disabled
    }

    override func viewDidLoad() {
        super.viewDidLoad()
        navigationItem.leftBarButtonItem = UIBarButtonItem(
            systemItem: .close,
            primaryAction: UIAction { [weak self] _ in
                self?.dismiss(animated: true)
            })
    }
}

// Present the help sheet from another view controller.
let helpNavigationController = UINavigationController(rootViewController: HelpViewController())
helpNavigationController.sheetPresentationController?.detents = [.medium()]
present(helpNavigationController, animated: true)
```

In UIKit, the system reads the vertical presentation preference from the view controller that’s onscreen. System containers forward the request to their active content: [`UINavigationController`](../UIKit/uinavigationcontroller.md) forwards to its top view controller, and [`UITabBarController`](../UIKit/uitabbarcontroller.md) forwards to its selected view controller. This lets a content view controller’s preference apply to the window as well or to the nearest presentation.

If you build a custom container view controller, override [`childForPreferredVerticalBarBehavior`](../UIKit/uiviewcontroller/childforpreferredverticalbarbehavior.md) to return the view controller whose preference you want the system to use, or return `nil` to use the container’s own [`preferredVerticalBarBehavior`](../UIKit/uiviewcontroller/preferredverticalbarbehavior.md). When the container switches to a different view controller, or changes its own preference, call [`setNeedsUpdateOfVerticalBarConfiguration()`](../UIKit/uiviewcontroller/setneedsupdateofverticalbarconfiguration%28%29.md) so the system reads the preference again.

### Place a custom bar

The system toolbar and tab bar already account for the areas that the device reserves, such as the cameras and the Dynamic Island, so prefer them to a custom bar. If your UIKit app does build its own bar, position it with a bar layout region rather than calculating its position from safe area insets or reserved regions. Create a bar layout region for the edge where your bar goes with [`bar(onEdge:)`](../UIKit/uiview/layoutregion/bar%28onedge%29-52kes.md), and pass it to [`layoutGuide(for:)`](../UIKit/uiview/layoutguide%28for%29.md). The layout guide it returns has the system’s standard bar size, and stays clear of the system controls on that edge, such as the status bar, so your bar lines up with the system bars.

To find the edge where the system places bars vertically, read the [`verticalBarEdge`](../UIKit/uitraitcollection/verticalbaredge.md) trait. Register for changes to [`systemTraitsAffectingVerticalBarEdge`](../UIKit/uitraitcollection/systemtraitsaffectingverticalbaredge-475st.md) to move your bar when the edge changes. The following example places a custom bar on the edge where the system places bars vertically, and along the bottom edge in contexts that don’t place bars vertically:

```swift
class CanvasViewController: UIViewController {
    let barStack = UIStackView()
    private var barConstraints: [NSLayoutConstraint] = []

    override func viewDidLoad() {
        super.viewDidLoad()
        barStack.spacing = 8
        barStack.translatesAutoresizingMaskIntoConstraints = false
        // Add the bar's buttons.
        view.addSubview(barStack)
        updateBarPlacement()

        registerForTraitChanges(
            UITraitCollection.systemTraitsAffectingVerticalBarEdge
        ) { (self: Self, _) in
            self.updateBarPlacement()
        }
    }

    private func updateBarPlacement() {
        let edge: NSDirectionalRectEdge
        switch traitCollection.verticalBarEdge {
        case .leading: edge = .leading
        case .trailing: edge = .trailing
        default: edge = .bottom
        }

        let guide = view.layoutGuide(for: .bar(onEdge: edge))
        NSLayoutConstraint.deactivate(barConstraints)
        if edge == .bottom {
            barStack.axis = .horizontal
            barConstraints = [
                barStack.centerXAnchor.constraint(equalTo: guide.centerXAnchor),
                barStack.centerYAnchor.constraint(equalTo: guide.centerYAnchor),
            ]
        } else {
            barStack.axis = .vertical
            barConstraints = [
                barStack.centerXAnchor.constraint(equalTo: guide.centerXAnchor),
                barStack.topAnchor.constraint(equalTo: guide.topAnchor),
            ]
        }
        NSLayoutConstraint.activate(barConstraints)
    }
}
```

## See Also

### Related Documentation
- [Preparing your app for iPhone Duo](./preparing-your-app-for-iphone-duo.md)
  Update your iOS app to dynamically resize for inner and outer displays, adjust your layout for the folding display, and adapt bars for vertical layout.
- [Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo)
  An app designed for iPhone Duo adapts seamlessly to both displays, providing a continuous experience as the device opens and closes.


---

*[View on Apple Developer](https://developer.apple.com/documentation/technologyoverviews/adjusting-bar-behavior-on-iphone-duo)*
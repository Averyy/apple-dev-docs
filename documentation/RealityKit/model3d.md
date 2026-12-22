# Model3D

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

A view that asynchronously loads and displays a 3D model.

**Availability**:
- visionOS 1.0+

## Declaration

```swift
struct Model3D<Content> where Content : View
```

## Mentions

- [Controlling the layout behavior of a reality view](./controlling-the-layout-behavior-of-a-realityview.md)

## Overview

Use `Model3D` to embed a 3D model from a USD file or Reality file in your SwiftUI app.

You can use methods on the [`ResolvedModel3D`](./resolvedmodel3d.md) type as well as standard view modifiers to adjust the size of the model to fit your app’s interface. Here, the [`resizable(_:)`](./resolvedmodel3d/resizable%28_%29.md) method scales the model to fit the current view. Then, the [`aspectRatio(_:contentMode:)`](../SwiftUI/view/aspectratio%28_,contentmode%29-771ow.md) view modifier adjusts this resizing behavior to maintain the model’s original aspect ratio, rather than scaling the `x`,` y`-, and `z` axes independently to fit the robot to the full frame of the view.

```swift
 Model3D(named: "Robot-Drummer") { model in
     model
         .resizable()
         .aspectRatio(contentMode: .fit)
 } placeholder: {
     ProgressView()
 }
```

If loading from a remote URL, this view uses the shared [`URLSession`](../Foundation/urlsession.md) instance to load a model from the specified URL, and then display it. For example, you can display a model that’s stored on a server:

```swift
 Model3D(url: URL(string: "https://example.com/robot.usdz")!)
     .frame(width: 300, height: 600)
```

Until the model loads, the view displays a standard placeholder that fills the available space. After the load completes successfully, the view updates to display the model. In the example above, the model is smaller than the frame, and so appears smaller than the placeholder.

You can specify a custom placeholder using [`init(url:content:placeholder:)`](./model3d/init%28url,content,placeholder%29.md). With this initializer, you can also use the `content` parameter to manipulate the loaded model. For example, you can add a modifier to make the loaded image resizable:

```swift
 let url = URL(string: "https://example.com/robot.usdz")!
 Model3D(url: url) { model in
     model.resizable()
 } placeholder: {
     ProgressView()
 }
 .frame(width: 50, height: 50)
```

For this example, [`Model3D`](./model3d.md) shows a  [`ProgressView`](../SwiftUI/progressview.md) first, and then the model scaled to fit in the specified frame:

> ❗ **Important**: You can’t apply [`ResolvedModel3D`](./resolvedmodel3d.md)-specific modifiers, like [`resizable(_:)`](./resolvedmodel3d/resizable%28_%29.md), directly to a `Model3D`. Instead, apply them to the `ResolvedModel3D` instance that your `content` closure gets when defining the view’s appearance.

To gain more control over the loading process, use the [`init(url:transaction:content:)`](./model3d/init%28url,transaction,content%29.md) initializer, which takes a `content` closure that receives a [`Model3DPhase`](./model3dphase.md) to indicate the state of the loading operation. Return a view that’s appropriate for the current phase:

```swift
 let url = URL(string: "https://example.com/robot.usdz")!
 Model3D(url: url) { phase in
     if let model = phase.model {
         model // Displays the loaded model.
     } else if phase.error != nil {
         Color.red // Indicates an error.
     } else {
         Color.blue // Acts as a placeholder.
     }
 }
```

## Topics

### Creating a Model3D
- [init(named: String, bundle: Bundle?)](./model3d/init%28named,bundle%29.md)
  Loads and displays a model by name, by searching through the specified `Foundation/Bundle`.
- [init<Model, Placeholder>(named: String, bundle: Bundle?, content: (ResolvedModel3D) -> Model, placeholder: () -> Placeholder)](./model3d/init%28named,bundle,content,placeholder%29.md)
  Loads and displays a modifiable model by name, by searching through the specified [`Bundle`](../Foundation/bundle.md), using a custom placeholder until the model loads.
- [init(named: String, bundle: Bundle?, transaction: Transaction, content: (Model3DPhase) -> Content)](./model3d/init%28named,bundle,transaction,content%29.md)
  Loads and displays a modifiable model by name, by searching through the specified [`Bundle`](../Foundation/bundle.md), in phases.
- [init(url: URL)](./model3d/init%28url%29.md)
  Loads and displays a model from the specified URL.
- [init<Model, Placeholder>(url: URL, content: (ResolvedModel3D) -> Model, placeholder: () -> Placeholder)](./model3d/init%28url,content,placeholder%29.md)
  Loads and displays a modifiable model from the specified URL using a custom placeholder until the model loads.
- [init(url: URL, transaction: Transaction, content: (Model3DPhase) -> Content)](./model3d/init%28url,transaction,content%29.md)
  Loads and displays a modifiable model from the specified URL in phases.
### Loading a model asset
- [init(asset: Model3DAsset)](./model3d/init%28asset%29.md)
- [init<Model>(asset: Model3DAsset, content: (ResolvedModel3D) -> Model)](./model3d/init%28asset,content%29.md)
### Loading from a catalog
- [init(from: Entity.ConfigurationCatalog, configurations: [String : String]?)](./model3d/init%28from,configurations%29.md)
  Loads and displays a model using the provided `ConfigurationCatalog` and configuration choices.
- [init<Model, Placeholder>(from: Entity.ConfigurationCatalog, configurations: [String : String]?, content: (ResolvedModel3D) -> Model, placeholder: () -> Placeholder)](./model3d/init%28from,configurations,content,placeholder%29.md)
  Loads and displays a modifiable model using the provided `ConfigurationCatalog` and configuration choices using a custom placeholder until the model loads.
- [init(from: Entity.ConfigurationCatalog, configurations: [String : String]?, transaction: Transaction, content: (Model3DPhase) -> Content)](./model3d/init%28from,configurations,transaction,content%29.md)
  Loads and displays a modifiable model using the provided `ConfigurationCatalog` and configuration choices in phases.
### Accessing content
- [init<Model, Placeholder>(named: String, bundle: Bundle?, content: (ResolvedModel3D) -> Model, placeholder: () -> Placeholder)](./model3d/init%28named,bundle,content,placeholder%29.md)
  Loads and displays a modifiable model by name, by searching through the specified [`Bundle`](../Foundation/bundle.md), using a custom placeholder until the model loads.
- [init<Model, Placeholder>(url: URL, content: (ResolvedModel3D) -> Model, placeholder: () -> Placeholder)](./model3d/init%28url,content,placeholder%29.md)
  Loads and displays a modifiable model from the specified URL using a custom placeholder until the model loads.

## Relationships

### Conforms To
- [View](../SwiftUI/view.md)

## See Also

### SwiftUI 3D model presentation
- [enum Model3DPhase](./model3dphase.md)
  The current phase of the asynchronous model loading operation.
- [struct ResolvedModel3D](./resolvedmodel3d.md)
  A view for displaying static three-dimensional models.
- [struct Model3DPlaceholderContent](./model3dplaceholdercontent.md)
  A container view that presents either a 3D model or a placeholder for one.
- [class Model3DAsset](./model3dasset.md)
  A container used to represent the asset loaded into the Model3D View.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/model3d)*
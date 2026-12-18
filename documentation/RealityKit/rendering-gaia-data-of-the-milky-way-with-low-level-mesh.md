# Rendering Gaia data of the Milky Way with a low-level mesh

**Framework**: RealityKit  
**Role**: Sample Code  
**Download**: [SpatialDataVisualizer.zip](https://docs-assets.developer.apple.com/published/097346e2395e/SpatialDataVisualizer.zip)

Render millions of data points efficiently using a low-level mesh to create an interactive flyby of star systems for iOS, macOS, tvOS, and visionOS.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+
- Xcode 27.0+

## Overview

This sample renders the Gaia dataset in 3D space across Apple platforms. The European Space Agency’s Gaia mission has cataloged nearly 1.5 billion stars in the Milky Way Galaxy, including data such as position, brightness, temperature, and velocity. The sample uses an adapted subset of that catalog and draws each star as an individual point.

[Video: A recording of the Spatial Data Visualizer sample running on Apple Vision Pro. Initially, the app shows a model made of points. The person uses a two-hand pinch gesture to resize the model, and then double-taps to zoom the model out, revealing a starfield with the Milky Way in the background. A long pinch gesture makes the stars begin moving. Another double tap zooms the model back down to its original size, revealing the Doppler coloring.](https://developer.apple.com/tutorials/videos/com.apple.RealityKit/visualizing-large-datasets-with-low-level-mesh-hero.mp4)

The sample demonstrates several key concepts to render a large dataset efficiently:

- Processing the data offline so the app loads a compact, ready-to-render format.
- Creating a [`LowLevelMesh`](./lowlevelmesh.md) with point topology so RealityKit renders each star as a single primitive.
- Applying a [`ShaderGraphMaterial`](./shadergraphmaterial.md) that computes color, dimming, and motion effects on the Graphics Processing Unit (GPU).
- Supporting multiple platforms with a single codebase.

The sections below introduce each concept and link to an article with the details.

## Process the Gaia data

The sample includes a `gaia` script that prepares the catalog for rendering in two stages. The source pass downloads the raw Gaia archive and extracts only the fields the sample needs. The reduce pass converts that data into compact files, including converting spherical coordinates to Cartesian coordinates, and splits the result into multiple files so the app loads progressively.

For more information, see [Downloading and processing the Gaia dataset](./downloading-and-processing-the-gaia-dataset.md).

## Build the mesh

The sample describes each star with a custom vertex structure that holds its position, color, velocity, magnitude, and Doppler color. It writes those vertices directly into a [`LowLevelMesh`](./lowlevelmesh.md) buffer and uses a mesh part with point topology, so RealityKit renders each vertex as an individual point instead of connecting vertices into triangles.

For more information, see [Creating a low-level mesh for star data](./creating-a-low-level-mesh-for-star-data.md).

## Render with a shader graph material

The sample attaches a [`ShaderGraphMaterial`](./shadergraphmaterial.md) to the mesh and uses it to compute the visual effects on the GPU. The material switches between star color and Doppler color, dims stars by magnitude and by distance from the camera, and animates stars along their velocity vectors.

For more information, see [Implementing shader graph materials for star data](./implementing-shader-graph-materials-for-star-data.md).

## Support multiple platforms

The sample shares one RealityKit visualization across iOS, iPadOS, macOS, tvOS, and visionOS. A shared `Presentation` protocol and a SwiftUI interface adapt gestures and input to each platform, and an adaptive performance system adds or hides data based on the frame rate of the device.

For more information, see [Supporting multiple platforms](./supporting-multiple-platforms.md).

## Configure the sample code project

The Spatial Data Visualizer project includes deployment targets for iOS, iPadOS, macOS, tvOS, and visionOS and runs in Simulator. The project also includes a `gaia` script for optional downloading and processing of the data. Run the script in Terminal on macOS with the following commands, in order. The first command downloads and extracts the data, and the second command optimizes it for the app:

```sh
gaia --command source && gaia --command reduce
```

The sample supports multiple interaction mechanisms based on platform:

- iOS - Tap and drag to rotate. Magnify gesture to resize. Double tap to zoom the point of view. Long tap to toggle stellar motion.
- macOS - Click and drag and rotation trackpad gesture to rotate. Magnify trackpad gesture to resize. Double click to zoom the point of view. Long click to toggle stellar motion.
- tvOS - On the Siri Remote, tap and drag to rotate. Double click to zoom the point of view. Long click or Play/Pause to toggle stellar motion.
- visionOS - Pinch and drag to translate. Two hand pinch to rotate and resize. Double pinch to zoom the point of view. Long pinch to toggle stellar motion.

## Attribution

#### Credit: ESA, Gaia DPAC.

This work makes use of data from the [European Space Agency](https://esa.int)’s (ESA) [Gaia](https://www.cosmos.esa.int/gaia) mission, processed by the Gaia Data Processing and Analysis Consortium [DPAC](https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement.

The data for this sample is used under the European Space Agency’s [Gaia Data License](https://www.cosmos.esa.int/web/gaia-users/license).

This sample uses an adapted subset of data covered by the [Creative Commons Attribution-NonCommercial 3.0 IGO license](https://creativecommons.org/licenses/by-nc/3.0/igo/).

## Topics

### Sample features
- [Downloading and processing the Gaia dataset](./downloading-and-processing-the-gaia-dataset.md)
  Prepare a scientific dataset for GPU rendering by staging a long download and a fast, local optimization pass.
- [Creating a low-level mesh for star data](./creating-a-low-level-mesh-for-star-data.md)
  Define a custom vertex layout and populate a low-level mesh so RealityKit renders each data point as an individual GPU primitive.
- [Implementing shader graph materials for star data](./implementing-shader-graph-materials-for-star-data.md)
  Compute per-frame color, dimming, and motion effects on the GPU by driving a shader graph material from custom vertex data.
- [Supporting multiple platforms](./supporting-multiple-platforms.md)
  Share a single RealityKit visualization across Apple platforms by adapting gestures, input, and data loading to each platform’s strengths.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/rendering-gaia-data-of-the-milky-way-with-low-level-mesh)*
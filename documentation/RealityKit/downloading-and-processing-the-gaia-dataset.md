# Downloading and processing the Gaia dataset

**Framework**: RealityKit  
**Role**: Sample Code  
**Download**: [SpatialDataVisualizer.zip](https://docs-assets.developer.apple.com/published/097346e2395e/SpatialDataVisualizer.zip)

Prepare a scientific dataset for GPU rendering by staging a long download and a fast, local optimization pass.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+
- Xcode 27.0+

## Overview

Files of large, scientific datasets can span terabytes, contain fields a visualization app doesn’t use, and encode values with more precision than a real-time renderer requires. Loading such data as-is stalls startup, wastes memory, and forces the CPU to reshape values every frame.

A two-stage pipeline solves these problems:

- A long-running source pass fetches the raw archive and extracts only the fields the sample needs at full precision.
- A quick reduce pass transforms that intermediate data into a compact, GPU-ready layout — trimming significant digits, converting coordinate systems, and splitting the result into files that support progressive loading. Because the source pass is expensive but stable and the reduce pass is cheap, the script supports iterating on the app-facing format without repaying the download cost.

The sections that follow show how to apply this pattern to the Gaia data catalog, producing files that [`LowLevelMesh`](./lowlevelmesh.md) and a [`ShaderGraphMaterial`](./shadergraphmaterial.md) can consume with minimal runtime work.

The Gaia mission has scanned visible stars in the Milky Way, with Data Release 3 containing information on almost 1.5 billion stars — approximately 1 terabyte of data. Even the subset of roughly 21 million stars with complete position, temperature, magnitude, and motion data is too large to visualize directly. The script needs to download and process this data into a format optimized for the sample’s presentation.

The data processing happens in two stages: source and reduce. The source pass downloads and extracts the necessary data, while the reduce pass optimizes it for app use.

> ⚠️ **Warning**: The full download of Gaia data takes many hours to complete, even with a high-bandwidth internet connection. Because the full dataset is 1 TB, the script only processes a portion at a time. That process and the resulting data may take many gigabytes. Ensure that you have enough disk space for storing the data prior to starting the download.

> **Note**: Gaia data are distributed under the [CC BY-NC 3.0 IGO](https://creativecommons.org/licenses/by-nc/3.0/igo/deed.en) license. For details and guidelines concerning commercial use of the Gaia data, see the European Space Agency’s [Terms and Conditions](https://www.cosmos.esa.int/web/esdc/terms-and-conditions#TC1).

## Download and extract the data

The source pass is a long-running download that extracts all necessary data from the Gaia archive. The data comes as HTTP file downloads, which the script retrieve using a [`URLSession`](../Foundation/urlsession.md) from Foundation. It identifies the files to download by reading the `_MD5SUM.txt` manifest file on the server, which lists all data filenames.

To handle potential script failures, it skips any file whose downloaded, decompressed, or extracted output already exists on disk. This allows it to resume where it left off if the download becomes interrupted for any reason. The script starts downloads in order by filename, but it runs several at once, so files may finish out of order.

To maximize download performance, the sample uses Swift concurrency with [withThrowingTaskGroup(of:)](https://docs.swift.org/latest/documentation/swift/withthrowingtaskgroup(of:returning:isolation:body:)/) and [`activeProcessorCount`](../Foundation/processinfo/activeprocessorcount.md) to balance processor count, download time, decompression time, and disk space usage. Because downloads are slow and light on CPU work, the script runs more than one task per processor core, and meters out new tasks to limit memory and disk use.

```swift
try await withThrowingTaskGroup(of: Void.self) { group in
    // Identify the number of processor cores, optimizing for download speed, memory, and storage.
    // Because downloads can be slow and don't require heavy CPU work, providing more than one task
    // per processor keeps the processor better utilized. Reduce this value to reduce memory usage,
    // because each task that runs simultaneously loads another data file into memory.
    let maxDownloadTasks = ProcessInfo.processInfo.activeProcessorCount * 2
    var currentDownloadTasks = 0

    // For each file to download, prepare an async task.
    for fileIndex in fileNames.indices {
        let fileName = fileNames[fileIndex]

        ...

        let destPath = sourcedPath + "/" + fileName.dropLast(".csv.gz".count)

        // If the sourced data already contains a fully processed file of the same name, don't download
        // and process it again. The download can take hours, so this check helps when the tool exits
        // partway through. Note that if you choose different attributes from the previous download,
        // you need to remove the existing sourced files.
        if FileManager.default.fileExists(atPath: destPath) {
            logger.info("skipping sourced \(fileName)")

            continue
        }

        // For every downloadable file, prepare an async task for processing.
        group.addTask {
            let remoteURL = gdr3SourceURL.appendingPathComponent(String(fileName))

            // Download and unzip the data file before selecting and writing out the desired attribute values.
            if let downloadedPath = await downloadFile(from: remoteURL) {
                let unzippedPath = try await gunzip(downloadedPath)
                let selectedAttributes = select(unzippedPath)
                let fileData = Data(selectedAttributes.utf8)

                ...

                // Write the sourced and selected data to the destination path.
                try fileData.write(to: URL(filePath: destPath))

                // Clean up by removing the unzipped download.
                try FileManager.default.removeItem(atPath: unzippedPath)
            }
        }

        currentDownloadTasks += 1

        // Meter the download tasks as a proportion of processor cores.
        // This ensures tasks don't overwhelm the CPU, occur roughly in order, and minimize memory
        // and storage overhead.
        while currentDownloadTasks >= maxDownloadTasks || (currentDownloadTasks > 0 && fileIndex == fileNames.count) {
            try await group.next()

            currentDownloadTasks -= 1
        }
    }
}
```

For each file, the script downloads, decompresses, and extracts the required data in one step. By default, it selects only the required data from stars that have all necessary Gaia measurements:

- **`dec`**: A star’s declination, “up/down” vertical location of stars in the night sky in degrees.
- **`distance_gspphot`**: Distance to the star in parsecs.
- **`parallax`**: Inverse of the distance in milliarcseconds.
- **`phot_g_mean_mag`**: Brightness of the star in unitless relative magnitude to other stars.
- **`pmdec`**: Proper motion in declination direction in milliarcseconds/year.
- **`pmra`**: Proper motion, the apparent motion of a body in the sky relative to the center of the solar system, in the right ascension direction in milliarcseconds/year.
- **`ra`**: A star’s right ascension, “left/right” horizontal location of stars in the night sky in degrees.
- **`radial_velocity`**: The speed away or toward the center of the solar system, determined by spectroscopic Doppler shift, in kilometers/second.
- **`random_index`**: A random index to select scientifically relevant subsets of data.
- **`teff_gspphot`**: Stellar temperature in kelvin.

The script uses command-line tools to decompress the files and writes the selected values, unmodified, for the reduce pass to process in the next step. It discards any star with a missing or zero value for one of these fields.

## Optimize the data for the app

The reduce pass is quick in comparison to the source pass, performing local data processing to massage the data into a format and size appropriate for the sample app. The script performs as much work ahead of time as possible so, this pass performs “static” data processing whose results don’t change at runtime. Because the long source pass stores exact data, it can be run once iterate quickly during the reduce pass to find the best app file setup.

The script optimizes the data layout and minimize file size by saving data with the minimum required significant digits and storing values as integers with short property names to save space in [`Codable`](../Swift/codable.md) serialization.

In particular, it converts spherical coordinates to Cartesian coordinates so the data is immediately ready for [`LowLevelMesh`](./lowlevelmesh.md) and shader graph with minimal processing at app runtime. The app still performs temperature-to-color conversion at runtime because temperature data is already a small integer suitable for serialization.

The following code converts each star’s position to Cartesian coordinates, and then scales the values by `100` and stores them as integers, which keeps two significant digits and produces much smaller JSON than full-precision floats:

```swift
// Convert right ascension, declination, and distance into Cartesian coordinates.
let pi180 = Float.pi / 180.0
let negRaPi180 = -ra * pi180
let decPi180 = dec * pi180
let x = distance * cos(negRaPi180) * cos(decPi180)
let y = distance * sin(negRaPi180) * cos(decPi180)
let z = distance * sin(decPi180)

...

// Multiply all values by 100 to convert them to integers. This preserves at least
// two significant digits of data, and produces a much smaller data file when
// stored as strings in JSON, compared to float notation at full precision.
// Smaller files load faster and let the sample include more data. Temperature is
// already a relatively small integer value, so no changes are necessary.
let xInt = Int(x * 100)
let yInt = Int(y * 100)
let zInt = Int(z * 100)
let dxInt = Int(dx * 100)
let dyInt = Int(dy * 100)
let dzInt = Int(dz * 100)
let tInt = Int(temperature)
let mInt = Int(magnitude * 100)

// Load all values into the codable `Attributes` structure for rapid loading in the sample app.
let attribute = Attributes(x: xInt,
                           y: yInt,
                           z: zInt,
                           dx: dxInt,
                           dy: dyInt,
                           dz: dzInt,
                           t: tInt,
                           m: mInt)
```

## Enable progressive loading

Even after optimization, the data files take time to load in the sample app. The script lays out multiple files for staggered loading and randomizes data across files so each file provides a representative sample. This means each file the sample opens doesn’t show new areas of data — it just adds greater detail to the existing visualization. This progressive loading strategy keeps the sample app responsive while building up the complete dataset.

The script shuffles the stars, keeps the requested total, and then writes them out in equal-size files:

```swift
var fileCount = 0
let totalIntegerStarCount = Int(totalStarCount * 1_000_000)
let starsPerFile = Int(totalIntegerStarCount / reducedFileCount)

// Randomize all stars in the attribute list. The remote server provides the source data in chunks
// that divide the sky. Randomizing ensures the general shape of the data is visible from the first load.
// Each additional file the app loads fills out the general shape with greater detail.
// To generate a scientifically representative subset of stars, use the downloaded `random_index` attribute.
reducedAttributes.shuffle()

// When the star attribute array shuffles, extract the total requested star count.
// To make this sample scientifically representative, use the `random_index` attribute.
reducedAttributes = [Attributes](reducedAttributes.prefix(totalIntegerStarCount))

// Divide the randomized stars into individual files for staggered loading.
while !reducedAttributes.isEmpty {
    let attributeCount = reducedAttributes.count > starsPerFile ? starsPerFile : reducedAttributes.count
    let slicedAttributes = Array(reducedAttributes.prefix(attributeCount))
    let reducedData = try JSONEncoder().encode(slicedAttributes)
    let reducedFilePath = reducedPath + "/" + "\(fileCount)"

    reducedAttributes.removeFirst(attributeCount)

    ...

    try reducedData.write(to: URL(filePath: reducedFilePath))

    fileCount += 1
}
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/downloading-and-processing-the-gaia-dataset)*
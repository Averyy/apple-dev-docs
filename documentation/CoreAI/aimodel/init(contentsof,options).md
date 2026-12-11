# init(contentsOf:options:)

**Framework**: Core AI  
**Kind**: init  
**Role**: Initializer

Creates an [`AIModel`](../aimodel.md) from a `.aimodel`or `.aimodelc` file.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+
- watchOS 27.0+

## Declaration

```swift
init(contentsOf modelURL: URL, options: SpecializationOptions = .default) async throws
```

## Mentions

- [Compiling Core AI models ahead of time](../compiling-core-ai-models-ahead-of-time.md)
- [Integrating on-device AI models in your app with Core AI](../integrating-on-device-ai-models-in-your-app-with-core-ai.md)
- [Managing model specialization and caching](../managing-model-specialization-and-caching.md)

## Discussion

This initializer specializes the model if needed, caching the result for future calls.

Specializing the model can take a significant amount of time depending on model size and the compute unit types it targets. This initializer always uses the [`default`](../aimodelcache/default.md) cache.

> **Throws**: If specializing or loading the model fails.

## Parameters

- `modelURL`: The URL of a `.aimodel` or `.aimodelc` file.
- `options`: Options for the specialization process.

## See Also

### Creating a model
- [init?(resolvingBookmark: Data) throws](./init%28resolvingbookmark%29.md)
  Create an `AIModel`  by resolving bookmark data pointing to its specialized asset in a cache


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/aimodel/init(contentsof:options:))*
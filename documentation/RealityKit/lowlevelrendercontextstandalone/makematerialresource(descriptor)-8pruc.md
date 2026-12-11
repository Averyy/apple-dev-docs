# makeMaterialResource(descriptor:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Asynchronously compiles a material resource from a geometry modifier, surface shader, and lighting function.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
nonisolated(nonsending)
final func makeMaterialResource(descriptor: LowLevelMaterialResource.Descriptor) async throws -> sending LowLevelMaterialResource
```

**Other overloads**:

```swift
final func makeMaterialResource(descriptor: LowLevelMaterialResource.Descriptor) throws -> sending LowLevelMaterialResource
```

## Return Value

A newly compiled [`LowLevelMaterialResource`](../lowlevelmaterialresource.md).

## Discussion

> **Throws**: An error if shader compilation fails.

## Parameters

- `descriptor`: The geometry modifier, surface shader, and lighting function to compile into a material.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrendercontextstandalone/makematerialresource(descriptor:)-8pruc)*
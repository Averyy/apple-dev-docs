# gaussSeidel(iterationCount:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Type Method

Gauss-Seidel solver for a cloth simulation.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
static func gaussSeidel(iterationCount: Int = 1) -> ClothSimulationComponent.Solver
```

## Return Value

A Gauss-Seidel solver configuration.

## Discussion

This is the default solver. It provides the best trade-off between accuracy and performance in most cases.

## Parameters

- `iterationCount`: The number of solver iterations to perform per time step.

## See Also

### Creating a solver
- [static func jacobi(iterationCount: Int) -> ClothSimulationComponent.Solver](./jacobi%28iterationcount%29.md)
  Jacobi solver for a cloth simulation.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothsimulationcomponent/solver-swift.struct/gaussseidel(iterationcount:))*
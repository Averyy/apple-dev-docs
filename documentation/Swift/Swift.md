# Swift

**Framework**: Swift  
**Kind**: module  
**Role**: Framework

Build apps using a powerful open language.

**Availability**:
- iOS 8.0+
- iPadOS 8.0+
- Mac Catalyst 13.0+
- macOS 10.10+
- tvOS 9.0+
- visionOS 1.0+
- watchOS 2.0+

## Overview

Swift includes modern features like type inference, optionals, and closures, which make the syntax concise yet expressive. Swift ensures your code is fast and efficient, while its memory safety and native error handling make the language safe by design. Writing Swift code is interactive and fun in Swift Playgrounds, playgrounds in Xcode, and REPL.

```swift
var interestingNumbers = [
    "primes": [2, 3, 5, 7, 11, 13, 17],
    "triangular": [1, 3, 6, 10, 15, 21, 28],
    "hexagonal": [1, 6, 15, 28, 45, 66, 91]
]

for key in interestingNumbers.keys {
    interestingNumbers[key]?.sort(by: >)
}

print(interestingNumbers["primes"]!)
// Prints "[17, 13, 11, 7, 5, 3, 2]"
```

The Swift standard library defines a base layer of functionality for writing Swift programs, including:

- Fundamental data types such as [`Int`](./int.md), [`Double`](./double.md), and [`String`](./string.md)
- Common data structures such as [`Array`](./array.md), [`Dictionary`](./dictionary.md), and [`Set`](./set.md)
- Global functions such as [`print(_:separator:terminator:)`](./print%28_,separator,terminator%29.md) and [`abs(_:)`](./abs%28_%29.md)
- Protocols, such as [`Collection`](./collection.md) and [`Equatable`](./equatable.md), that describe common abstractions, customize operations, or replace boilerplate code

### Learn Swift

If you’re new to Swift, read [The Swift Programming Language](https://docs.swift.org/swift-book/) for a quick tour, a comprehensive language guide, and a full reference manual. If you’re new to programming, check out [Swift Playgrounds](https://www.apple.com/swift/playgrounds/) on iPad.

Swift is developed in the open. To learn more about the open source Swift project and community, visit [Swift.org](https://swift.org).

## Topics

### Swift language
- [Swift updates](../Updates/swift.md)
  Learn about important changes to Swift.
- [Adopting strict concurrency in Swift 6 apps](./adoptingswift6.md)
  Enable strict concurrency checking to find data races at compile time.
### Values and collections
- [Numbers and Basic Values](./numbers-and-basic-values.md)
  Model data with numbers, Boolean values, and other fundamental types.
- [Strings and Text](./strings-and-text.md)
  Work with text using Unicode-safe strings.
- [Collections](./collections.md)
  Store and organize data using arrays, dictionaries, sets, and other data structures.
- [Time](./time-and-duration.md)
  Measure how long an operation takes and determine schedules in the future.
### Tools for your types
- [Basic Behaviors](./basic-behaviors.md)
  Use your custom types in operations that depend on testing for equality or order and as members of sets and dictionaries.
- [Encoding, Decoding, and Serialization](./encoding-decoding-and-serialization.md)
  Serialize and deserialize instances of your types with implicit or customized encoding.
- [Initialization with Literals](./initialization-with-literals.md)
  Allow values of your type to be expressed using different kinds of literals.
### Programming tasks
- [Input and Output](./input-and-output.md)
  Print values to the console, read from and write to text streams, and use command line arguments.
- [Debugging and Reflection](./debugging-and-reflection.md)
  Fortify your code with runtime checks, and examine your values’ runtime representation.
- [Macros](./macros.md)
  Generate boilerplate code and perform other compile-time operations.
- [Concurrency](./concurrency.md)
  Perform asynchronous and parallel operations.
- [Key-Path Expressions](./key-path-expressions.md)
  Use key-path expressions to access properties dynamically.
- [Manual Memory Management](./manual-memory-management.md)
  Allocate and manage memory manually.
- [Type Casting and Existential Types](./type-casting-and-existential-types.md)
  Perform casts between types or represent values of any type.
- [C Interoperability](./c-interoperability.md)
  Use imported C types or call C variadic functions.
- [Operator Declarations](./operator-declarations.md)
  Work with prefix, postfix, and infix operators.
### Language interoperability
- [C Interoperability](./c-interoperability.md)
  Use imported C types or call C variadic functions.
### Related frameworks
- [Observation](../Observation/Observation.md)
  Make responsive apps that update the presentation when underlying data changes.
- [Distributed](../Distributed/Distributed.md)
  Build systems that run distributed code across multiple processes and devices.
- [RegexBuilder](../RegexBuilder/RegexBuilder.md)
  Use an expressive domain-specific language to build regular expressions, for operations like searching and replacing in text.
- [Synchronization](../Synchronization/Synchronization.md)
  Build synchronization constructs using low-level, primitive operations.
### Data modeling
- [Choosing Between Structures and Classes](./choosing-between-structures-and-classes.md)
  Decide how to store data and model behavior.
- [Adopting Common Protocols](./adopting-common-protocols.md)
  Make your custom types easier to use by ensuring that they conform to Swift protocols.
### Data flow and control flow
- [Maintaining State in Your Apps](./maintaining-state-in-your-apps.md)
  Use enumerations to capture and track the state of your app.
- [Preventing Timing Problems When Using Closures](./preventing-timing-problems-when-using-closures.md)
  Understand how different API calls to your closures can affect your app.
### Language interoperability with Objective-C and C
- [Migrating Your Objective-C Code to Swift](./migrating-your-objective-c-code-to-swift.md)
  Learn the recommended steps to migrate your code.
- [Objective-C interoperability](./objective-c-interoperability.md)
  Apply distinct Objective-C features in your Swift code.
- [Objective-C and C Code Customization](./objective-c-and-c-code-customization.md)
  Apply macros to your Objective-C APIs to customize how they’re imported into Swift.
- [Cocoa Design Patterns](./cocoa-design-patterns.md)
  Adopt and interoperate with Cocoa design patterns in your Swift apps.
- [Imported C and Objective-C APIs](./imported-c-and-objective-c-apis.md)
  Use native Swift syntax to interoperate with types and functions in C and Objective-C.
### Language interoperability with C++
- [Mixing Languages in an Xcode project](./mixinglanguagesinanxcodeproject.md)
  Use C++ APIs in Swift – and Swift APIs in C++ – in a single framework target, and consume the framework’s APIs in a separate app target.
- [Calling APIs Across Language Boundaries](./callingapisacrosslanguageboundaries.md)
  Use a variety of C++ APIs in Swift – and vice-versa – across multiple targets and frameworks in an Xcode project.
### Deprecated
- [Deprecated](./deprecated.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/Swift)*
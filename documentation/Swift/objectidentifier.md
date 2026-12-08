# ObjectIdentifier

**Framework**: Swift  
**Kind**: struct  
**Role**: Structure

A unique identifier for a class instance, actor instance, or metatype.

**Availability**:
- iOS 8.0+
- iPadOS 8.0+
- Mac Catalyst 13.0+
- macOS 10.10+
- tvOS 9.0+
- visionOS 1.0+
- watchOS 2.0+

## Declaration

```swift
@frozen
struct ObjectIdentifier
```

## Overview

This unique identifier is valid for comparisons only during the lifetime of the instance.

In Swift, only instances of classes, instances of actors, and metatypes have unique identities. There’s no notion of identity for structures, enumerations, functions, or tuples.

## Topics

### Initializers
- [init(AnyObject)](./objectidentifier/init%28_%29-223xw.md)
  Creates an instance that uniquely identifies the given class instance.
- [init(any (~Copyable & ~Escapable).Type)](./objectidentifier/init%28_%29-52bz1.md)
  Creates an instance that uniquely identifies the given metatype.
- [init(any Any.Type)](./objectidentifier/init%28_%29-86u7l.md)
### Default Implementations
- [AtomicOptionalRepresentable Implementations](./objectidentifier/atomicoptionalrepresentable-implementations.md)
- [AtomicRepresentable Implementations](./objectidentifier/atomicrepresentable-implementations.md)
- [Comparable Implementations](./objectidentifier/comparable-implementations.md)
- [CustomDebugStringConvertible Implementations](./objectidentifier/customdebugstringconvertible-implementations.md)
- [Equatable Implementations](./objectidentifier/equatable-implementations.md)
- [Hashable Implementations](./objectidentifier/hashable-implementations.md)

## Relationships

### Conforms To
- [AtomicOptionalRepresentable](../Synchronization/atomicoptionalrepresentable.md)
- [AtomicRepresentable](../Synchronization/atomicrepresentable.md)
- [BitwiseCopyable](./bitwisecopyable.md)
- [Comparable](./comparable.md)
- [ConvertibleToBytes](./convertibletobytes.md)
- [Copyable](./copyable.md)
- [CustomDebugStringConvertible](./customdebugstringconvertible.md)
- [Equatable](./equatable.md)
- [Escapable](./escapable.md)
- [Hashable](./hashable.md)
- [Sendable](./sendable.md)
- [SendableMetatype](./sendablemetatype.md)

## See Also

### Querying Runtime Values
- [struct Mirror](./mirror.md)
  A representation of the substructure and display style of an instance of any type.
- [func type<T, Metatype>(of: borrowing T) -> Metatype](./type%28of%29.md)
  Returns the dynamic type of a value.
- [func == ((), ()) -> Bool](./eqeq%28_,_%29-958in.md)
  Returns a Boolean value indicating whether the corresponding components of two tuples are equal.
- [func != ((), ()) -> Bool](./noteq%28_,_%29-18co7.md)
  Returns a Boolean value indicating whether any corresponding components of the two tuples are not equal.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/objectidentifier)*
# value

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

value will be nil in the following cases:

**Availability**:
- iOS 16.1+
- iPadOS 16.1+
- Mac Catalyst 16.1+
- macOS 13.0+
- tvOS 16.1+
- visionOS 1.0+
- watchOS 9.1+

## Declaration

```swift
var value: Any? { get }
```

```objc
@property (nonatomic, copy, readonly, nullable) id value;
```

## Discussion

- There was an error.  In this case, “error” will not be nil.
- The attribute is nullable and the value of the attribute is null.

If value is not nil, the actual type of value will depend on the schema-defined (typically defined in the Matter specification) type of the attribute as follows:

- list: NSArray of whatever type the list entries are.
- struct: The corresponding structure interface defined by Matter.framework
- octet string: NSData
- string: NSString
- discrete/analog types: NSNumber

Derived types (in the Matter specification sense) are represented the same as the base type, except for “string” (which is a derived type of “octet string” in the specification).


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrattributereport/value)*
# setValue(_:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Change the value of the attribute to a new value.  The value is a data-value as documented in MTRBaseDevice.h.

**Availability**:
- iOS 17.6+
- iPadOS 17.6+
- Mac Catalyst 17.6+
- macOS 14.6+
- tvOS 17.6+
- visionOS 1.0+
- watchOS 10.6+

## Declaration

```swift
func setValue(_ value: [String : Any]) -> Bool
```

```objc
- (BOOL) setValue:(NSDictionary<NSString *,id> *) value;
```

## Discussion

Will fail if the attribute is not a valid data-value.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrserverattribute/setvalue(_:))*
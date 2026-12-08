# body

**Framework**: Foundation Models  
**Kind**: property  
**Role**: Instance Property  
**Required**: Yes

The content of the dynamic profile.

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
@LanguageModelSession
.DynamicProfileBuilder var body: Self.Body { get }
```

## See Also

### Implementing a profile body
- [associatedtype Body : LanguageModelSession.DynamicProfile](./body-swift.associatedtype.md)
  The type of dynamic profile that represent this profile.
- [struct DynamicInstructionsBuilder](../../dynamicinstructionsbuilder.md)
  A result builder that combines tools and other content into dynamic instructions.
- [protocol DynamicInstructions](../../dynamicinstructions.md)
  A type that represents dynamic instructions.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/languagemodelsession/dynamicprofile/body-swift.property)*
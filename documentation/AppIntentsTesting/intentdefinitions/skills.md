# skills

**Framework**: App Intents Testing  
**Kind**: property  
**Role**: Instance Property

The definitions of the app’s skills, keyed by skill name.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- tvOS 27.3+
- visionOS 27.3+
- watchOS 27.3+

## Declaration

```swift
var skills: IntentDefinitions.DefinitionCollection<SkillDefinition> { get }
```

## Discussion

```swift
let definitions = IntentDefinitions(bundleIdentifier: "com.apple.example")
let planTripSkill = definitions.skills["plan-trip"]
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/appintentstesting/intentdefinitions/skills)*
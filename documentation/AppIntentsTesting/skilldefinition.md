# SkillDefinition

**Framework**: App Intents Testing  
**Kind**: struct  
**Role**: Structure

A definition that identifies one of an app’s skills by the app’s bundle identifier and the skill’s name.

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
struct SkillDefinition
```

## Overview

Get a skill definition from the [`skills`](./intentdefinitions/skills.md) collection of the app’s [`IntentDefinitions`](./intentdefinitions.md):

```swift
let definitions = IntentDefinitions(bundleIdentifier: "com.apple.example")
let planTripSkill = definitions.skills["plan-trip"]
```

## Topics

### Instance Properties
- [let bundleIdentifier: String](./skilldefinition/bundleidentifier.md)
  The bundle identifier of the app that includes this skill.
- [let skillName: String](./skilldefinition/skillname.md)
  The skill’s name.

## Relationships

### Conforms To
- [Decodable](../Swift/decodable.md)
- [Encodable](../Swift/encodable.md)
- [Equatable](../Swift/equatable.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/appintentstesting/skilldefinition)*
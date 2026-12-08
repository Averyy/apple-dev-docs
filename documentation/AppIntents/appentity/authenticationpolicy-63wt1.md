# authenticationPolicy

**Framework**: App Intents  
**Kind**: property  
**Role**: Type Property

The authentication policy to enforce when the system accesses this entity.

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
static var authenticationPolicy: IntentAuthenticationPolicy { get }
```

## Discussion

This is the minimum policy for each of the entity’s properties. A property’s own `authenticationPolicy` can make it stricter; a weaker one is raised to this policy. The default value of this property is [`IntentAuthenticationPolicy.alwaysAllowed`](../intentauthenticationpolicy/alwaysallowed.md).


---

*[View on Apple Developer](https://developer.apple.com/documentation/appintents/appentity/authenticationpolicy-63wt1)*
# LSLinkSecurityManager

**Framework**: LinkSecurity  
**Kind**: class  
**Role**: Class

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
class LSLinkSecurityManager
```

```objc
@interface LSLinkSecurityManager : NSObject
```

## Overview

Store and check links to be handled with additional security

## Topics

### Creating a shared instance
- [class var shared: LSLinkSecurityManager](./lslinksecuritymanager/shared.md)
### Flagging a URL
- [func addFlaggedURL(URL)](./lslinksecuritymanager/addflaggedurl%28_%29.md)
- [func addFlaggedURLs([URL])](./lslinksecuritymanager/addflaggedurls%28_%29.md)
### Checking flagged status
- [var hasFlaggedURLs: Bool](./lslinksecuritymanager/hasflaggedurls.md)
- [func checkIsFlaggedURL(URL, completion: (Bool) -> Void)](./lslinksecuritymanager/checkisflaggedurl%28_,completion%29.md)

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/linksecurity/lslinksecuritymanager)*
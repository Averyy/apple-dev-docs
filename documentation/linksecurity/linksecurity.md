# LinkSecurity

**Framework**: LinkSecurity  
**Kind**: module  
**Role**: Framework

Flag web URLs that require additional security handling, and check a web URL’s flagged status.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+
- watchOS 27.0+

## Overview

Use [`LSLinkSecurityManager`](./lslinksecuritymanager.md) to flag a web URL as needing enhanced security handling, and to check whether a web URL already carries that flag. Access every operation through the shared instance and a web URL’s flagged status is visible system-wide.

```swift
import LinkSecurity

LSLinkSecurityManager.shared.addFlaggedURL(url)
let isFlagged = await LSLinkSecurityManager.shared.isFlaggedURL(url)
```

Flagging is additive only and non web URLs are ignored.

## Topics

### Essentials
- [class LSLinkSecurityManager](./lslinksecuritymanager.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/linksecurity)*
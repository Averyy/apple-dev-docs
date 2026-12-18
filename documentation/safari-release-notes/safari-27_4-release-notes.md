# Safari 27.4 Beta Release Notes

**Framework**: Safari Release Notes  
**Role**: Article

Released December 15, 2026 — 27.4 beta (20626.2.3)

## Overview

Safari 27.4 beta is available for iOS 27.4 beta, iPadOS 27.4 beta, visionOS 27.4 beta, macOS 27.4 beta, macOS 26, and macOS Sequoia.

### Forms

#### Resolved Issues

- Fixed `<selectedcontent>` to omit `<script>`, `<iframe>`, `<frame>`, `<embed>`, and `<object>` elements when cloning the selected `<option>`, to match the proposed HTML specification change. (193016454)

### Rendering

#### Resolved Issues

- Fixed text with stacked combining marks, such as zalgo text, being clipped or not repainted correctly, and fixed canvas `measureText()` `actualBoundingBoxAscent` and `actualBoundingBoxDescent` ignoring combining mark offsets. (193514185)

### WebRTC

#### Resolved Issues

- Fixed remote tracks staying muted, and remote video staying at `HAVE_NOTHING`, after a peer rolls back its initial offer during perfect negotiation. (192594236)

## See Also

### Version 27
- [Safari 27.3 Release Notes](./safari-27_3-release-notes.md)
  Released December 14, 2026 — 27.3 (20626.1.17)
- [Safari 27.2 Release Notes](./safari-27_2-release-notes.md)
  Released October 26, 2026 — 27.2 (20625.2.8)
- [Safari 27.1 Release Notes](./safari-27_1-release-notes.md)
  Released October 23, 2026 — 27.1 (20625.1.29)
- [Safari 27 Release Notes](./safari-27-release-notes.md)
  Released September 14, 2026 — 27.0 (20625.1.29)


---

*[View on Apple Developer](https://developer.apple.com/documentation/safari-release-notes/safari-27_4-release-notes)*
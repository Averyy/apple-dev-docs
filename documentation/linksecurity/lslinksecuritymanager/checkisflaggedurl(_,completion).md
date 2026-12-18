# checkIsFlaggedURL(_:completion:)

**Framework**: LinkSecurity  
**Kind**: method  
**Role**: Instance Method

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
func checkIsFlaggedURL(_ url: URL, completion: @escaping @Sendable (Bool) -> Void)
```

```swift
func isFlaggedURL(_ url: URL) async -> Bool
```

```objc
- (void) checkIsFlaggedURL:(NSURL *) url completion:(void (^)(BOOL )) completion;
```

## Discussion

Check if a given URL is flagged

## Parameters

- `url`: The URL to check
- `completion`: A completion handler with an argument indicating if the URL is flagged

## See Also

### Checking flagged status
- [var hasFlaggedURLs: Bool](./hasflaggedurls.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/linksecurity/lslinksecuritymanager/checkisflaggedurl(_:completion:))*
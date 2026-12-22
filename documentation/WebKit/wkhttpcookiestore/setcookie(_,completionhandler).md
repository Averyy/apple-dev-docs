# setCookie(_:completionHandler:)

**Framework**: WebKit  
**Kind**: method  
**Role**: Instance Method

Adds a cookie to the cookie store.

**Availability**:
- iOS 11.0+
- iPadOS 11.0+
- Mac Catalyst 13.1+
- macOS 10.13+
- visionOS 1.0+

## Declaration

```swift
func setCookie(_ cookie: HTTPCookie, completionHandler: (@MainActor @Sendable () -> Void)? = nil)
```

```swift
func setCookie(_ cookie: HTTPCookie) async
```

```objc
- (void) setCookie:(NSHTTPCookie *) cookie completionHandler:(void (^)(void)) completionHandler;
```

## Parameters

- `cookie`: The cookie to add.
- `completionHandler`: A completion handler block to execute asynchronously after the method successfully stores the cookie. This block has no return value and no parameters.

## See Also

### Managing cookies
- [func getAllCookies(([HTTPCookie]) -> Void)](./getallcookies%28_%29.md)
  Fetches all stored cookies asynchronously and delivers them to the specified completion handler.
- [func delete(HTTPCookie, completionHandler: (() -> Void)?)](./delete%28_,completionhandler%29.md)
  Deletes the specified cookie.


---

*[View on Apple Developer](https://developer.apple.com/documentation/webkit/wkhttpcookiestore/setcookie(_:completionhandler:))*
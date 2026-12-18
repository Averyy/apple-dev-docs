# ForbiddenNoPassingTestError

**Framework**: Retention Messaging API  
**Kind**: dictionary  
**Role**: Object

An error that indicates that passing a performance test is required before you can set a URL for the production environment.

**Availability**:
- Retention Messaging API 1.4+

## Declaration

```
object ForbiddenNoPassingTestError
```

## Overview

Your server needs to pass a performance test before you can call the [`Configure Realtime URL`](./configure-realtime-url.md) endpoint to set a URL for your production environment. For more information, see [`Initiate Performance Test`](./initiate-performance-test.md).

## Properties

- `errorCode` (number): **Allowed Values**: `4030026`
- `errorMessage` (string): **Allowed Values**: `A performance test must be passed before setting a production realtime URL.`

## See Also

### Errors
- [object AltTextTooLongError](./alttexttoolongerror.md)
  An error that indicates the alternative text for an image is too long.
- [object BodyTooLongError](./bodytoolongerror.md)
  An error that indicates the body text is too long.
- [object DefaultMessageNotFoundError](./defaultmessagenotfounderror.md)
  An error that indicates a default message isn’t configured.
- [object ExistingPerformanceTestRunError](./existingperformancetestrunerror.md)
  An error that indicates an error with an existing test.
- [object ForbiddenAppNotBundlePrincipalAppError](./forbiddenappnotbundleprincipalapperror.md)
  An error that indicates the requesting app isn’t the principal app of the subscription bundle or suite.
- [object HeaderTooLongError](./headertoolongerror.md)
  An error that indicates the header text is too long.
- [object ImageAlreadyExistsError](./imagealreadyexistserror.md)
  An error that indicates the image identifier already exists.
- [object ImageInUseError](./imageinuseerror.md)
  An error that indicates the image is currently in use as part of a message, so you can’t delete it.
- [object ImageNotApprovedError](./imagenotapprovederror.md)
  An error that indicates the image isn’t in the approved state, so you can’t configure it as part of a default message.
- [object ImageNotFoundError](./imagenotfounderror.md)
  An error that indicates the system can’t find the image identifier.
- [object InvalidImageError](./invalidimageerror.md)
  An error that indicates the image that’s uploading is invalid.
- [object InvalidLocaleError](./invalidlocaleerror.md)
  An error that indicates the locale is invalid.
- [object InvalidPerformanceTestRequestError](./invalidperformancetestrequesterror.md)
  An error the API returns that indicates the performance test request is invalid.
- [object InvalidProductIdError](./invalidproductiderror.md)
  An error that indicates the product ID is invalid.
- [object InvalidRequestIdError](./invalidrequestiderror.md)
  An error that indicates the request ID is invalid.


---

*[View on Apple Developer](https://developer.apple.com/documentation/retentionmessaging/forbiddennopassingtesterror)*
# ExtensibleSSOPlatformSSO_UserCreationObject

**Framework**: Device Management  
**Kind**: dictionary  
**Role**: Object

Settings for creating new users via Platform SSO.

**Availability**:
- macOS 27.0+

## Declaration

```
object ExtensibleSSOPlatformSSO_UserCreationObject
```

## Topics

### Objects
- [object ExtensibleSSOPlatformSSO_UserCreation_TokenToUserMappingObject](./extensiblessoplatformsso_usercreation_tokentousermappingobject.md)
  The attribute mapping to use when creating users, or for authorization.

## Properties

- `EnableAtLogin` (boolean): Enables creating users at the Login Window with an `AuthenticationMethod` of either `Password` or `SmartCard`. Requires `UseSharedDeviceKeys` to be `true`.

  **Default**: `false`
- `EnableFirstUserDuringSetup` (boolean): If `true`, the device uses Platform SSO to create the first user account on the Mac during `Setup Assistant`.

  **Default**: `true`
- `EnableRegistrationDuringSetup` (boolean): If `true`, the system enables the Platform SSO registration process during Setup Assistant. Set this key to `true` when you use the `com.apple.psso.required` error response to configure Platform SSO before enrollment. Requires `UseSharedDeviceKeys` to be `true`.

  **Default**: `false`
- `NewUserAuthenticationMethods` ([string]): The set of authentication methods to use for newly created accounts at login or during `Setup Assistant`. The system uses `Password` and `SmartCard` if this key isn’t present.

  **Allowed Values**: `Password`, `SmartCard`, `AccessKey`, `OpenID`
- `NewUserAuthorizationMode` (string): The permission to apply to newly created accounts at login. Allowed values:

  - `Standard`: The account is a standard user.
  - `Admin`: The system adds the account to the local administrators group.
  - `Groups`: The system assigns groups to the account using `Authorization.AdministratorGroups`, `Authorization.AdditionalGroups`, or `Authorization.AuthorizationGroups`.
  - `Temporary`: The system uses a temporary session configuration for newly created accounts at login. Requires `UseSharedDeviceKeys` to be `true`.

  **Allowed Values**: `Standard`, `Admin`, `Groups`, `Temporary`
- `TemporarySessionQuickLogin` (boolean): If `true`, the system uses a quicker Authenticated Guest Mode login to Mac behavior. The system erases user data from only select locations in the user home directory after each session completes. Once every eight hours the system erases the full user home directory after a session completes. Turn this on for shared environments that have a high frequency of short sessions.

  **Default**: `false`
- `TokenToUserMapping` (ExtensibleSSOPlatformSSO_UserCreation_TokenToUserMappingObject): The attribute mapping to use when creating users, or for authorization.

## See Also

### Objects
- [object ExtensibleSSOPlatformSSO_AccessKeyObject](./extensiblessoplatformsso_accesskeyobject.md)
  Settings for Access Key authentication.
- [object ExtensibleSSOPlatformSSO_AccountObject](./extensiblessoplatformsso_accountobject.md)
  Account display and profile settings.
- [object ExtensibleSSOPlatformSSO_AdditionalHTTPHeadersObject](./extensiblessoplatformsso_additionalhttpheadersobject.md)
  A dictionary with keys and values that are strings. The keys are HTTP header names, and the values are HTTP header values. The device adds these headers to nonce, pre-authentication, login, key and key exchange requests for Platform SSO. The device limits the number of headers to 20, the length of the header name to 128 characters, and the length of the header value to 2048 characters.
- [object ExtensibleSSOPlatformSSO_AuthorizationObject](./extensiblessoplatformsso_authorizationobject.md)
  Settings for authorization prompts and group management.
- [object ExtensibleSSOPlatformSSO_PoliciesObject](./extensiblessoplatformsso_policiesobject.md)
  Policies for login, unlock, and FileVault behavior.
- [object ExtensibleSSOPlatformSSO_WebAuthenticationObject](./extensiblessoplatformsso_webauthenticationobject.md)
  Settings for web authentication behavior.


---

*[View on Apple Developer](https://developer.apple.com/documentation/devicemanagement/extensiblessoplatformsso_usercreationobject)*
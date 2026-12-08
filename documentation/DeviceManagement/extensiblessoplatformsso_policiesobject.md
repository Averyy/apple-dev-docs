# ExtensibleSSOPlatformSSO_PoliciesObject

**Framework**: Device Management  
**Kind**: dictionary  
**Role**: Object

Policies for login, unlock, and FileVault behavior.

**Availability**:
- macOS 27.0+

## Declaration

```
object ExtensibleSSOPlatformSSO_PoliciesObject
```

## Properties

- `AlwaysUseLoginUI` (boolean): If `true`, the system uses the Platform SSO login UI at the Login Window, screensaver unlock, and FileVault unlock for every configuration that supports it. If `false`, the system uses the Platform SSO login UI only when `AuthenticationMethod` is set to `OpenID`, or when `LoginPolicy`, `UnlockPolicy` or `FileVaultPolicy` are set to `RequireTouchID` or `RequireTouchIDOrWatch`.

  Available: macOS 27.2+

  **Default**: `false`
- `AuthenticationGracePeriod` (integer): The amount of time (in seconds) after receiving or updating a `Policies.FileVault`, `Policies.Login`, or `Policies.Unlock` that the system can use unregistered local accounts. Required when `AllowAuthenticationGracePeriod` is set.
- `FileVault` ([string]): The policy to apply when using Platform SSO at FileVault unlock on a Mac with Apple silicon.

  - `AttemptAuthentication`: The device attempts Platform SSO authentication before proceeding. If offline, unlock continues if the local account password matches. If online and the credential is incorrect, then the device requires a successful Platform SSO authentication is required, even if taken offline. Only use when `AuthenticationMethod` is `Password`.
  - `RequireAuthentication`: The device requires Platform SSO authentication before proceeding. If the device is offline and `AllowOfflineGracePeriod` is enabled, then the device uses the offline `OfflineGracePeriod` to determine if the user can proceed or not. If online and the credential is incorrect, then the device requires a valid Platform SSO authentication to proceed, regardless of the `OfflineGracePeriod`. If the account isn’t registered for Platform SSO and `AllowAuthenticationGracePeriod` is enabled, then the device uses `AuthenticationGracePeriod` to determine if the user can proceed or not. Only use when `AuthenticationMethod` is `Password`.
  - `AllowOfflineGracePeriod`: The device allows the use of the `OfflineGracePeriod`. If `AllowOfflineGracePeriod` isn’t set, then the device denies offline access. Only use when `AuthenticationMethod` is `Password` and `RequireAuthentication` is enabled, or `AuthenticationMethod` is `OpenID`.
  - `AllowAuthenticationGracePeriod`: The device allows the use of the `AuthenticationGracePeriod` for other local accounts when `RequireAuthentication` is enabled. The `AuthenticationGracePeriod` starts when any of the policies are updated. If `AllowAuthenticationGracePeriod` isn’t set, then the device denies unregistered account access. Only use when `AuthenticationMethod` is `Password`.
  - `RequireTouchID`: The device requires the use of Touch ID (and not Apple Watch) for FileVault unlock. Use only when `AuthenticationMethod` is `Password` or `UserSecureEnclaveKey` and `UseSharedDeviceKeys` is `true`.
  - `RequireTouchIDOrWatch`: The device requires the use of Touch ID or Apple Watch for FileVault unlock. Use only when `AuthenticationMethod` is `Password` or `UserSecureEnclaveKey` and `UseSharedDeviceKeys` is `true`.
  - `AllowOpenIDForTouchIDFallback`: The device allows web login as a fallback if Touch ID fails or isn’t available. Use only when `AuthenticationMethod` is `Password` or `UserSecureEnclaveKey`.

  **Allowed Values**: `AttemptAuthentication`, `RequireAuthentication`, `AllowOfflineGracePeriod`, `AllowAuthenticationGracePeriod`, `RequireTouchID`, `RequireTouchIDOrWatch`, `AllowOpenIDForTouchIDFallback`
- `Login` ([string]): The policy to apply when using Platform SSO at the Login Window.

  - `AttemptAuthentication`: The device attempts Platform SSO authentication before proceeding. If offline, login continues if the local account password matches. If online and the credential is incorrect, then the device requires a successful Platform SSO authentication to proceed, even if taken offline. Only use when `AuthenticationMethod` is `Password`.
  - `RequireAuthentication`: The device requires Platform SSO authentication before proceeding. If the device is offline and `AllowOfflineGracePeriod` is enabled, then the device uses the offline `OfflineGracePeriod` to determine if the user can proceed or not. If online and the credential is incorrect, then the device requires a valid Platform SSO authentication to proceed, regardless of the `OfflineGracePeriod`. If the account isn’t registered for Platform SSO and `AllowAuthenticationGracePeriod` is enabled, then the device uses the `AuthenticationGracePeriod` to determine if the user can proceed or not. Only use when `AuthenticationMethod` is `Password`.
  - `AllowOfflineGracePeriod`: The device allows the use of the `OfflineGracePeriod`. If `AllowOfflineGracePeriod` isn’t set, then the device denies offline access. Only use when `AuthenticationMethod` is `Password` and `RequireAuthentication` is enabled, or `AuthenticationMethod` is `OpenID`.
  - `AllowAuthenticationGracePeriod`: The device allows the use of the `AuthenticationGracePeriod` for other local accounts when `RequireAuthentication` is enabled. The `AuthenticationGracePeriod` starts when any of the policies have been updated. If `AllowAuthenticationGracePeriod` isn’t set, then the device denies unregistered account access. Only use when `AuthenticationMethod` is `Password`.
  - `RequireTouchID`: The device requires the use of Touch ID (and not Apple Watch) for login. Use only when `AuthenticationMethod` is `Password` or `UserSecureEnclaveKey` and `UseSharedDeviceKeys` is `true`.
  - `RequireTouchIDOrWatch`: The device requires the use of Touch ID or Apple Watch for login. Use only when `AuthenticationMethod` is `Password` or `UserSecureEnclaveKey` and `UseSharedDeviceKeys` is `true`.
  - `AllowOpenIDForTouchIDFallback`: The device allows web login as fallback if Touch ID fails or isn’t available. Use only when `AuthenticationMethod` is `Password` or `UserSecureEnclaveKey`.

  **Allowed Values**: `AttemptAuthentication`, `RequireAuthentication`, `AllowOfflineGracePeriod`, `AllowAuthenticationGracePeriod`, `RequireTouchID`, `RequireTouchIDOrWatch`, `AllowOpenIDForTouchIDFallback`
- `NonPlatformSSOAccounts` ([string]): The list of local accounts that aren’t subject to the `Policies.FileVault`, `Policies.Login`, or `Policies.Unlock` policies. The accounts don’t receive a prompt to register for Platform SSO.
- `OfflineGracePeriod` (integer): The amount of time (in seconds) after the last successful Platform SSO login for using a local account password offline. Required when setting `AllowOfflineGracePeriod`.
- `Unlock` ([string]): The policy to apply when using Platform SSO at screensaver unlock.

  - `AttemptAuthentication`: The device attempts Platform SSO authentication before proceeding. If offline, unlock will continue if the local account password matches. If online and the credential is incorrect, then the device requires a successful Platform SSO authentication to proceed, even if taken offline. Only use when `AuthenticationMethod` is `Password`.
  - `RequireAuthentication`: The device requires Platform SSO authentication before proceeding. If the device is offline and `AllowOfflineGracePeriod` is enabled, then the offline `OfflineGracePeriod` is used to determine if the user can proceed or not. If online and the credential is incorrect, then the device requires a valid Platform SSO authentication to proceed regardless of the `OfflineGracePeriod`. If the account isn’t registered for Platform SSO and `AllowAuthenticationGracePeriod` is enabled, then the device uses `AuthenticationGracePeriod` to determine if the user can proceed or not. Only use when `AuthenticationMethod` is `Password`.
  - `AllowOfflineGracePeriod`: The device allows the use of the `OfflineGracePeriod`. If `AllowOfflineGracePeriod` isn’t set, then the device denies offline access. Only use when `AuthenticationMethod` is `Password` and `RequireAuthentication` is enabled, or `AuthenticationMethod` is `OpenID`.
  - `AllowAuthenticationGracePeriod`: The device allows the use of the `AuthenticationGracePeriod` for other local accounts when `RequireAuthentication` is enabled. The `AuthenticationGracePeriod` starts when any of the policies have been updated. If `AllowAuthenticationGracePeriod` isn’t set, then the device denies the unregistered account access. Only use when `AuthenticationMethod` is `Password`.
  - `AllowTouchIDOrWatchForUnlock`: The device allows Touch ID or Apple Watch to unlock the screensaver instead of Platform SSO authentication when `RequireAuthentication` is enabled. Only use when `AuthenticationMethod` is `Password`.
  - `RequireTouchID`: The device requires the use of Touch ID (and not Apple Watch) for unlock. Use only when `AuthenticationMethod` is `Password` or `UserSecureEnclaveKey` and `UseSharedDeviceKeys` is `true`.
  - `RequireTouchIDOrWatch`: The device requires the use of Touch ID or Apple Watch for unlock. Use only when `AuthenticationMethod` is `Password` or `UserSecureEnclaveKey` and `UseSharedDeviceKeys` is `true`.
  - `AllowOpenIDForTouchIDFallback`: The device allows web login as fallback if Touch ID fails or isn’t available. Use only when `AuthenticationMethod` is `Password` or `UserSecureEnclaveKey`.

  **Allowed Values**: `AttemptAuthentication`, `RequireAuthentication`, `AllowOfflineGracePeriod`, `AllowAuthenticationGracePeriod`, `AllowTouchIDOrWatchForUnlock`, `RequireTouchID`, `RequireTouchIDOrWatch`, `AllowOpenIDForTouchIDFallback`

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
- [object ExtensibleSSOPlatformSSO_UserCreationObject](./extensiblessoplatformsso_usercreationobject.md)
  Settings for creating new users via Platform SSO.
- [object ExtensibleSSOPlatformSSO_WebAuthenticationObject](./extensiblessoplatformsso_webauthenticationobject.md)
  Settings for web authentication behavior.


---

*[View on Apple Developer](https://developer.apple.com/documentation/devicemanagement/extensiblessoplatformsso_policiesobject)*
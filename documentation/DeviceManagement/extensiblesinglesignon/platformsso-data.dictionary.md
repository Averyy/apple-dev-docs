# ExtensibleSingleSignOn.PlatformSSO

**Framework**: Device Management  
**Kind**: dictionary  
**Role**: Device Management Profile

The dictionary to configure Platform SSO. Requires setting `Type` to `Redirect`.

**Availability**:
- macOS 14.0+

## Declaration

```
object ExtensibleSingleSignOn.PlatformSSO
```

## Mentions

- [Implementing Platform SSO during Automated Device Enrollment](../implementing-platform-sso-during-automated-device-enrollment.md)

## Topics

### Objects
- [object ExtensibleSingleSignOn.PlatformSSO.AdditionalHTTPHeaders](./platformsso-data.dictionary/additionalhttpheaders-data.dictionary.md)
  A dictionary with keys and values that are strings. The keys are HTTP header names, and the values are HTTP header values. The device adds these headers to nonce, pre-authentication, login, key and key exchange requests for Platform SSO. The device limits the number of headers to 20, the length of the header name to 128 characters, and the length of the header value to 2048 characters.
- [object ExtensibleSingleSignOn.PlatformSSO.AuthorizationGroups](./platformsso-data.dictionary/authorizationgroups-data.dictionary.md)
  The pairing of Authorization Rights to group names.
- [object ExtensibleSingleSignOn.PlatformSSO.TokenToUserMapping](./platformsso-data.dictionary/tokentousermapping-data.dictionary.md)
  The attribute mapping to use when creating users, or for authorization.

## Properties

- `AccessKeyReaderGroupIdentifier` (data): The reader group identifier for use with the `AccessKey`. The value needs to match the configured access key. Required if `NewUserAuthenticationMethods` contains `AccessKey`.

  Available: macOS 26+
- `AccessKeyReaderIssuerCertificateUUID` (string): The `PayloadUUID` of a certificate payload for the issuer certificate of the `Terminal` identity of the access key. Other specifications refer to the key as the “Reader CA Public Key”. The key must be an elliptic curve key. Required if `NewUserAuthenticationMethods` includes `AccessKey`. The issuer of the Terminal identity of the access key needs to match this certificate, otherwise the device fails the authentication.

  Available: macOS 26.2+
- `AccessKeyTerminalIdentityUUID` (string): The `PayloadUUID` of an identity payload to use as the `Terminal` identity of the access key. The identity needs to be trusted by the access key. Required if `NewUserAuthenticationMethods` includes `AccessKey`. Allowed identity payload types:

  - `com.apple.security.pkcs12`
  - `com.apple.security.acme`
  - `com.apple.security.scep`

  Available: macOS 26+
- `AccountDisplayName` (string): The display name for the account in notifications and authentication requests.
- `AdditionalGroups` ([string]): The list of created groups that don’t have administrator access.
- `AdditionalHTTPHeaders` (ExtensibleSingleSignOn.PlatformSSO.AdditionalHTTPHeaders): A dictionary with keys and values that are strings. The keys are HTTP header names, and the values are HTTP header values. The device adds these headers to nonce, pre-authentication, login, key and key exchange requests for Platform SSO. The device limits the number of headers to 20, the length of the header name to 128 characters, and the length of the header value to 2048 characters.

  Available: macOS 27.2+
- `AdministratorGroups` ([string]): The list of groups to use for administrator access. The system requests membership during authentication.
- `AllowAccessKeyExpressMode` (boolean): If `true`, the system uses the access key in express mode, and doesn’t require authentication before use.

  Available: macOS 26+

  **Default**: `false`
- `AllowDeviceIdentifiersInAttestation` (boolean): If `true`, the system includes the device UDID and serial number in Platform SSO attestations.

  Available: macOS 15.4+

  **Default**: `false`
- `AllowWebLoginPasswordSync` (boolean): If `true`, the system detects the password during web login and synchronizes it to the local account password for the user.

  Available: macOS 27+

  **Default**: `false`
- `AlwaysUseLoginUI` (boolean): If `true`, the system uses the Platform SSO login UI at the Login Window, screensaver unlock, and FileVault unlock for every configuration that supports it. If `false`, the system uses the Platform SSO login UI only when `AuthenticationMethod` is set to `OpenID`, or when `LoginPolicy`, `UnlockPolicy` or `FileVaultPolicy` are set to `RequireTouchID` or `RequireTouchIDOrWatch`.

  Available: macOS 27.2+

  **Default**: `false`
- `AuthenticationGracePeriod` (integer): The amount of time (in seconds) after receiving or updating a `FileVaultPolicy`, `LoginPolicy`, or `UnlockPolicy` that the system can use unregistered local accounts. Required when `AllowAuthenticationGracePeriod` is set.

  Available: macOS 15+
- `AuthenticationMethod` (string): The Platform SSO authentication method to use with the extension. Requires the SSO extension to also support the method. Allowed values:

  - `Password`: The account uses a password for authentication.
  - `UserSecureEnclaveKey`: The account uses a Secure Enclave-backed key for authentication.
  - `SmartCard`: The account uses a smart card for authentication.
  - `OpenID`: The account uses OpenID for authentication. Available in macOS 27 and later. Requires `UseSharedDeviceKeys` to be `true`.

  **Allowed Values**: `Password`, `UserSecureEnclaveKey`, `SmartCard`, `OpenID`
- `AuthorizationGroups` (ExtensibleSingleSignOn.PlatformSSO.AuthorizationGroups): The pairing of Authorization Rights to group names. When using this, the system updates the Authorization Right to use the group.
- `EnableAuthorization` (boolean): Enables using identity provider accounts at authorization prompts. Requires `UseSharedDeviceKeys` to be `true`. The system assigns groups using `AdministratorGroups`, `AdditionalGroups`, or `AuthorizationGroups`.

  **Default**: `false`
- `EnableCreateFirstUserDuringSetup` (boolean): If `true`, the device uses Platform SSO to create the first user account on the Mac during `Setup Assistant`.

  Available: macOS 26+

  **Default**: `true`
- `EnableCreateUserAtLogin` (boolean): Enables creating users at the Login Window with an `AuthenticationMethod` of either `Password` or `SmartCard`. Requires `UseSharedDeviceKeys` to be `true`.

  **Default**: `false`
- `EnableRegistrationDuringSetup` (boolean): If `true`, the system enables the Platform SSO registration process during Setup Assistant on devices running macOS 26 and later. Set this key to `true` when you use the `com.apple.psso.required` error response to configure Platform SSO before enrollment. Requires `UseSharedDeviceKeys` to be `true`.

  Available: macOS 26+

  **Default**: `false`
- `FileVaultPolicy` ([string]): The policy to apply when using Platform SSO at FileVault unlock on a Mac with Apple silicon.

  - `AttemptAuthentication`: The device attempts Platform SSO authentication before proceeding. If offline, unlock continues if the local account password matches. If online and the credential is incorrect, then the device requires a successful Platform SSO authentication is required, even if taken offline. Only use when `AuthenticationMethod` is `Password`.
  - `RequireAuthentication`: The device requires Platform SSO authentication before proceeding. If the device is offline and `AllowOfflineGracePeriod` is enabled, then the device uses the offline `OfflineGracePeriod` to determine if the user can proceed or not. If online and the credential is incorrect, then the device requires a valid Platform SSO authentication to proceed, regardless of the `OfflineGracePeriod`. If the account isn’t registered for Platform SSO and `AllowAuthenticationGracePeriod` is enabled, then the device uses `AuthenticationGracePeriod` to determine if the user can proceed or not. Only use when `AuthenticationMethod` is `Password`.
  - `AllowOfflineGracePeriod`: The device allows the use of the `OfflineGracePeriod`. If `AllowOfflineGracePeriod` isn’t set, then the device denies offline access. Only use when `AuthenticationMethod` is `Password` and `RequireAuthentication` is enabled, or `AuthenticationMethod` is `OpenID`.
  - `AllowAuthenticationGracePeriod`: The device allows the use of the `AuthenticationGracePeriod` for other local accounts when `RequireAuthentication` is enabled. The `AuthenticationGracePeriod` starts when any of the policies are updated. If `AllowAuthenticationGracePeriod` isn’t set, then the device denies unregistered account access. Only use when `AuthenticationMethod` is `Password`.
  - `RequireTouchID`: The device requires the use of Touch ID (and not Apple Watch) for FileVault unlock. Use only when `AuthenticationMethod` is `Password` or `UserSecureEnclaveKey` and `UseSharedDeviceKeys` is `true`.
  - `RequireTouchIDOrWatch`: The device requires the use of Touch ID or Apple Watch for FileVault unlock. Use only when `AuthenticationMethod` is `Password` or `UserSecureEnclaveKey` and `UseSharedDeviceKeys` is `true`.
  - `AllowOpenIDForTouchIDFallback`: The device allows web login as a fallback if Touch ID fails or isn’t available. Use only when `AuthenticationMethod` is `Password` or `UserSecureEnclaveKey`.

  Available: macOS 15+

  **Allowed Values**: `AttemptAuthentication`, `RequireAuthentication`, `AllowOfflineGracePeriod`, `AllowAuthenticationGracePeriod`, `RequireTouchID`, `RequireTouchIDOrWatch`, `AllowOpenIDForTouchIDFallback`
- `LoginFrequency` (integer): The duration, in seconds, until the system requires a full login instead of a refresh. The default value is 64,800 (18 hours). The minimum value is 3600 (1 hour).

  **Default**: `64800`; **Minimum**: `3600`
- `LoginPolicy` ([string]): The policy to apply when using Platform SSO at the Login Window.

  - `AttemptAuthentication`: The device attempts Platform SSO authentication before proceeding. If offline, login continues if the local account password matches. If online and the credential is incorrect, then the device requires a successful Platform SSO authentication to proceed, even if taken offline. Only use when `AuthenticationMethod` is `Password`.
  - `RequireAuthentication`: The device requires Platform SSO authentication before proceeding. If the device is offline and `AllowOfflineGracePeriod` is enabled, then the device uses the offline `OfflineGracePeriod` to determine if the user can proceed or not. If online and the credential is incorrect, then the device requires a valid Platform SSO authentication to proceed, regardless of the `OfflineGracePeriod`. If the account isn’t registered for Platform SSO and `AllowAuthenticationGracePeriod` is enabled, then the device uses the `AuthenticationGracePeriod` to determine if the user can proceed or not. Only use when `AuthenticationMethod` is `Password`.
  - `AllowOfflineGracePeriod`: The device allows the use of the `OfflineGracePeriod`. If `AllowOfflineGracePeriod` isn’t set, then the device denies offline access. Only use when `AuthenticationMethod` is `Password` and `RequireAuthentication` is enabled, or `AuthenticationMethod` is `OpenID`.
  - `AllowAuthenticationGracePeriod`: The device allows the use of the `AuthenticationGracePeriod` for other local accounts when `RequireAuthentication` is enabled. The `AuthenticationGracePeriod` starts when any of the policies have been updated. If `AllowAuthenticationGracePeriod` isn’t set, then the device denies unregistered account access. Only use when `AuthenticationMethod` is `Password`.
  - `RequireTouchID`: The device requires the use of Touch ID (and not Apple Watch) for login. Use only when `AuthenticationMethod` is `Password` or `UserSecureEnclaveKey` and `UseSharedDeviceKeys` is `true`.
  - `RequireTouchIDOrWatch`: The device requires the use of Touch ID or Apple Watch for login. Use only when `AuthenticationMethod` is `Password` or `UserSecureEnclaveKey` and `UseSharedDeviceKeys` is `true`.
  - `AllowOpenIDForTouchIDFallback`: The device allows web login as fallback if Touch ID fails or isn’t available. Use only when `AuthenticationMethod` is `Password` or `UserSecureEnclaveKey`.

  Available: macOS 15+

  **Allowed Values**: `AttemptAuthentication`, `RequireAuthentication`, `AllowOfflineGracePeriod`, `AllowAuthenticationGracePeriod`, `RequireTouchID`, `RequireTouchIDOrWatch`, `AllowOpenIDForTouchIDFallback`
- `NewUserAuthenticationMethods` ([string]): The set of authentication methods to use for newly created accounts at login or during `Setup Assistant`. The system uses `Password` and `SmartCard` if this key isn’t present.

  Available: macOS 26+

  **Allowed Values**: `Password`, `SmartCard`, `AccessKey`, `OpenID`
- `NewUserAuthorizationMode` (string): The permission to apply to newly created accounts at login. Allowed values:

  - `Standard`: The account is a standard user.
  - `Admin`: The system adds the account to the local administrators group.
  - `Groups`: The system assigns groups to the account using `AdministratorGroups`, `AdditionalGroups`, or `AuthorizationGroups`.
  - `Temporary`: The system uses a temporary session configuration for newly created accounts at login. Requires `UseSharedDeviceKeys` to be `true`.

  **Allowed Values**: `Standard`, `Admin`, `Groups`, `Temporary`
- `NonPlatformSSOAccounts` ([string]): The list of local accounts that aren’t subject to the `FileVaultPolicy`, `LoginPolicy`, or `UnlockPolicy`. The accounts don’t receive a prompt to register for Platform SSO.

  Available: macOS 15+
- `OfflineGracePeriod` (integer): The amount of time (in seconds) after the last successful Platform SSO login for using a local account password offline. Required when setting `AllowOfflineGracePeriod`.

  Available: macOS 15+
- `SynchronizeProfilePicture` (boolean): If `true`, the system requests the user’s profile picture from the SSO extension.

  Available: macOS 26+

  **Default**: `false`
- `TemporarySessionQuickLogin` (boolean): If `true`, the system uses a quicker Authenticated Guest Mode login to Mac behavior. The system erases user data from only select locations in the user home directory after each session completes. Once every eight hours the system erases the full user home directory after a session completes. Turn this on for shared environments that have a high frequency of short sessions.

  Available: macOS 26+

  **Default**: `false`
- `TokenToUserMapping` (ExtensibleSingleSignOn.PlatformSSO.TokenToUserMapping): The attribute mapping to use when creating users, or for authorization.
- `UnlockPolicy` ([string]): The policy to apply when using Platform SSO at screensaver unlock.

  - `AttemptAuthentication`: The device attempts Platform SSO authentication before proceeding. If offline, unlock will continue if the local account password matches. If online and the credential is incorrect, then the device requires a successful Platform SSO authentication to proceed, even if taken offline. Only use when `AuthenticationMethod` is `Password`.
  - `RequireAuthentication`: The device requires Platform SSO authentication before proceeding. If the device is offline and `AllowOfflineGracePeriod` is enabled, then the offline `OfflineGracePeriod` is used to determine if the user can proceed or not. If online and the credential is incorrect, then the device requires a valid Platform SSO authentication to proceed regardless of the `OfflineGracePeriod`. If the account isn’t registered for Platform SSO and `AllowAuthenticationGracePeriod` is enabled, then the device uses `AuthenticationGracePeriod` to determine if the user can proceed or not. Only use when `AuthenticationMethod` is `Password`.
  - `AllowOfflineGracePeriod`: The device allows the use of the `OfflineGracePeriod`. If `AllowOfflineGracePeriod` isn’t set, then the device denies offline access. Only use when `AuthenticationMethod` is `Password` and `RequireAuthentication` is enabled, or `AuthenticationMethod` is `OpenID`.
  - `AllowAuthenticationGracePeriod`: The device allows the use of the `AuthenticationGracePeriod` for other local accounts when `RequireAuthentication` is enabled. The `AuthenticationGracePeriod` starts when any of the policies have been updated. If `AllowAuthenticationGracePeriod` isn’t set, then the device denies the unregistered account access. Only use when `AuthenticationMethod` is `Password`.
  - `AllowTouchIDOrWatchForUnlock`: The device allows Touch ID or Apple Watch to unlock the screensaver instead of Platform SSO authentication when `RequireAuthentication` is enabled. Only use when `AuthenticationMethod` is `Password`.
  - `RequireTouchID`: The device requires the use of Touch ID (and not Apple Watch) for unlock. Use only when `AuthenticationMethod` is `Password` or `UserSecureEnclaveKey` and `UseSharedDeviceKeys` is `true`.
  - `RequireTouchIDOrWatch`: The device requires the use of Touch ID or Apple Watch for unlock. Use only when `AuthenticationMethod` is `Password` or `UserSecureEnclaveKey` and `UseSharedDeviceKeys` is `true`.
  - `AllowOpenIDForTouchIDFallback`: The device allows web login as fallback if Touch ID fails or isn’t available. Use only when `AuthenticationMethod` is `Password` or `UserSecureEnclaveKey`.

  Available: macOS 15+

  **Allowed Values**: `AttemptAuthentication`, `RequireAuthentication`, `AllowOfflineGracePeriod`, `AllowAuthenticationGracePeriod`, `AllowTouchIDOrWatchForUnlock`, `RequireTouchID`, `RequireTouchIDOrWatch`, `AllowOpenIDForTouchIDFallback`
- `UserAuthorizationMode` (string): The permission to apply to an account each time the user authenticates. Allowed values:

  - `Standard`: The account is a standard user.
  - `Admin`: The system adds the account to the local administrators group.
  - `Groups`: The system assigns group to the account using `AdministratorGroups`, `AdditionalGroups`, or `AuthorizationGroups`.

  **Allowed Values**: `Standard`, `Admin`, `Groups`
- `UseSharedDeviceKeys` (boolean): If `true`, the system uses the same signing and encryption keys for all users. Only supported on the device channel.

  **Default**: `false`
- `WebLoginURLAllowList` ([string]): The set of allowed hosts that the system can load in the PSSO web view. Required if `AuthenticationMethod` is `OpenID`, or `NewUserAuthenticationMethods` contains `OpenID`.

  Available: macOS 27+

## See Also

### Objects
- [object ExtensibleSingleSignOn.ExtensionData](./extensiondata-data.dictionary.md)
  The additional data to pass to the app extension.


---

*[View on Apple Developer](https://developer.apple.com/documentation/devicemanagement/extensiblesinglesignon/platformsso-data.dictionary)*
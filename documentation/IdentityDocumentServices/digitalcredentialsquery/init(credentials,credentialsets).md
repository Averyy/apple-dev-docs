# init(credentials:credentialSets:)

**Framework**: IdentityDocumentServices  
**Kind**: init  
**Role**: Initializer

Initializes a query.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst
- macOS 27.3+

## Declaration

```swift
init(credentials: [DigitalCredentialsQuery.CredentialQuery], credentialSets: [DigitalCredentialsQuery.CredentialSetQuery] = [])
```

## Parameters

- `credentials`: The credentials requested.
- `credentialSets`: Groupings of credentials that satisfy the query, empty if unspecified.


---

*[View on Apple Developer](https://developer.apple.com/documentation/identitydocumentservices/digitalcredentialsquery/init(credentials:credentialsets:))*
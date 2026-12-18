# issueOperationalCertificate(forRequest:attestationInfo:controller:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method  
**Required**: Yes

Issues an operational certificate for the device that the controller is commissioning.

**Availability**:
- iOS 16.4+
- iPadOS 16.4+
- Mac Catalyst 16.4+
- macOS 13.3+
- tvOS 16.4+
- visionOS 1.0+
- watchOS 9.4+

## Declaration

```swift
func issueOperationalCertificate(forRequest csrInfo: MTROperationalCSRInfo, attestationInfo: MTRDeviceAttestationInfo, controller: MTRDeviceController, completion: @escaping @Sendable (MTROperationalCertificateChain?, (any Error)?) -> Void)
```

```swift
func issueOperationalCertificate(forRequest csrInfo: MTROperationalCSRInfo, attestationInfo: MTRDeviceAttestationInfo, controller: MTRDeviceController) async throws -> MTROperationalCertificateChain
```

```objc
- (void) issueOperationalCertificateForRequest:(MTROperationalCSRInfo *) csrInfo attestationInfo:(MTRDeviceAttestationInfo *) attestationInfo controller:(MTRDeviceController *) controller completion:(void (^)(MTROperationalCertificateChain *info, NSError *error)) completion;
```

## Discussion

When you set an `MTROperationalCertificateIssuer` for an [`MTRDeviceController`](../mtrdevicecontroller.md), the controller uses it to issue operational certificates as needed during commissioning.

Commissioning pauses when the controller calls `issueOperationalCertificate(forRequest:attestationInfo:controller:completion:)`, and resumes when you invoke the completion with a non-`nil` [`MTROperationalCertificateChain`](../mtroperationalcertificatechain.md). When you invoke the completion with an error, commissioning fails.

The controller calls this method on the dispatch queue that you provide with the issuer: the `operationalCertificateIssuerQueue` property of [`MTRDeviceControllerStartupParams`](../mtrdevicecontrollerstartupparams.md), or the `queue` argument to [`setOperationalCertificateIssuer(_:queue:)`](../mtrdevicecontrollerparameters/setoperationalcertificateissuer%28_,queue%29.md).

The `csrNonce` in the provided [`MTROperationalCSRInfo`](../mtroperationalcsrinfo.md) is the nonce that the controller sent in the `CSRRequest` command, and at this point it matches the nonce in the `CSRResponse` command.

## Parameters

- `csrInfo`: The certificate signing request (CSR) information that the device returned, as an [`MTROperationalCSRInfo`](../mtroperationalcsrinfo.md) object.
- `attestationInfo`: The device attestation information that the controller gathered during commissioning, as an [`MTRDeviceAttestationInfo`](../mtrdeviceattestationinfo.md) object.
- `controller`: The controller that is commissioning the device.
- `completion`: A handler that you call with the operational certificate chain, as an [`MTROperationalCertificateChain`](../mtroperationalcertificatechain.md) object, or with an error if you cannot issue the certificates. Commissioning resumes when you call the handler with a chain and fails when you call it with an error.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtroperationalcertificateissuer/issueoperationalcertificate(forrequest:attestationinfo:controller:completion:))*
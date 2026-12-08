# MTRError.Code

**Framework**: Matter  
**Kind**: enum  
**Role**: Enumeration

**Availability**:
- iOS 16.1+
- iPadOS 16.1+
- Mac Catalyst 16.1+
- macOS 13.0+
- tvOS 16.1+
- visionOS 1.0+
- watchOS 9.1+

## Declaration

```swift
enum Code
```

```c
enum MTRErrorCode : NSInteger;
```

## Topics

### Enumeration Cases
- [MTRError.Code.bufferTooSmall](./code/buffertoosmall.md)
  MTRErrorCodeGeneralError represents a generic Matter error with no further categorization.
- [MTRError.Code.cancelled](./code/cancelled.md)
  The operation was cancelled.
- [MTRError.Code.dnssdUnauthorized](./code/dnssdunauthorized.md)
- [MTRError.Code.fabricExists](./code/fabricexists.md)
  MTRErrorCodeFabricExists is returned when trying to commission a device into a fabric when it’s already part of that fabric.
- [MTRError.Code.generalError](./code/generalerror.md)
  MTRErrorCodeGeneralError represents a generic Matter error with no further categorization.
- [MTRError.Code.integrityCheckFailed](./code/integritycheckfailed.md)
  MTRErrorCodeGeneralError represents a generic Matter error with no further categorization.
- [MTRError.Code.invalidArgument](./code/invalidargument.md)
  MTRErrorCodeGeneralError represents a generic Matter error with no further categorization.
- [MTRError.Code.invalidIntegerValue](./code/invalidintegervalue.md)
  MTRErrorCodeGeneralError represents a generic Matter error with no further categorization.
- [MTRError.Code.invalidMessageLength](./code/invalidmessagelength.md)
  MTRErrorCodeGeneralError represents a generic Matter error with no further categorization.
- [MTRError.Code.invalidState](./code/invalidstate.md)
  MTRErrorCodeGeneralError represents a generic Matter error with no further categorization.
- [MTRError.Code.invalidStringLength](./code/invalidstringlength.md)
  MTRErrorCodeGeneralError represents a generic Matter error with no further categorization.
- [MTRError.Code.schemaMismatch](./code/schemamismatch.md)
  MTRErrorCodeSchemaMismatch means that provided data did not match the expected schema.
- [MTRError.Code.timeout](./code/timeout.md)
  MTRErrorCodeGeneralError represents a generic Matter error with no further categorization.
- [MTRError.Code.tlvDecodeFailed](./code/tlvdecodefailed.md)
- [MTRError.Code.unknownSchema](./code/unknownschema.md)
  MTRErrorCodeUnknownSchema means the schema for the given cluster/attribute, cluster/event, or cluster/command combination is not known.
- [MTRError.Code.wrongAddressType](./code/wrongaddresstype.md)
  MTRErrorCodeGeneralError represents a generic Matter error with no further categorization.
- [MTRError.Code.accessDenied](./code/accessdenied.md)
  Access to some resource was denied.
- [MTRError.Code.busy](./code/busy.md)
  A request was made to some entity, and that entity cannot handle the request right now, but might be able to at a different point in time.
- [MTRError.Code.notFound](./code/notfound.md)
  Something was requested that could not be located.
### Initializers
- [init?(rawValue: Int)](./code/init%28rawvalue%29.md)

## Relationships

### Conforms To
- [BitwiseCopyable](../../Swift/bitwisecopyable.md)
- [Equatable](../../Swift/equatable.md)
- [Hashable](../../Swift/hashable.md)
- [RawRepresentable](../../Swift/rawrepresentable.md)
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrerror/code)*
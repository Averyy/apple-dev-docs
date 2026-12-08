# getReferenceSex:error:

**Framework**: HealthKit  
**Kind**: method  
**Role**: Instance Method

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- visionOS 27.3+
- watchOS 27.3+

## Declaration

```objc
- (BOOL) getReferenceSex:(HKReferenceSex *) referenceSex error:(NSError **) error;
```

## Discussion

Reads the sex whose reference ranges should be used when classifying a clinical measurement for the user.

Before calling this method, the application should request authorization to access objects with the HKCharacteristicType identified by HKCharacteristicTypeIdentifierReferenceSex.


---

*[View on Apple Developer](https://developer.apple.com/documentation/healthkit/hkhealthstore/getreferencesex:error:)*
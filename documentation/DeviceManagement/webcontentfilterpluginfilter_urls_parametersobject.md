# WebContentFilterPluginFilter_URLs_ParametersObject

**Framework**: Device Management  
**Kind**: dictionary  
**Role**: Object

A dictionary containing URL filter parameters. Required when `Enabled` is `true`.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+

## Declaration

```
object WebContentFilterPluginFilter_URLs_ParametersObject
```

## Topics

### Objects
- [object WebContentFilterPluginFilter_URLs_Parameters_PIRObject](./webcontentfilterpluginfilter_urls_parameters_pirobject.md)
  A dictionary containing Private Information Retrieval server settings.

## Properties

- `FailClosed` (boolean): If `true`, the system blocks URLs if the filter is enabled, but it fails to make any filtering decision; for example, if there’s a communication failure with the PIR server. If `false`, the system allows URLs if the filter is enabled, but it fails to make any filtering decision.

  **Default**: `false`
- `PIR` (WebContentFilterPluginFilter_URLs_Parameters_PIRObject) *(required)*: A dictionary containing Private Information Retrieval server settings.
- `PrefilterFetchFrequency` (integer): The time interval in seconds that the system uses to periodically run the `NEURLFilterControlProvider` app extension. The default value is 86400 seconds (1 day). The minimum allowed value is 2700 seconds (45 minutes). The system allows `NEURLFilterControlProvider` implementations to download prefilter Bloom filter data onto the device periodically at the specified interval. Implementations need to allow for a slight difference between the scheduled time and the actual runtime of the task, due to the scheduling mechanism on the system.

  **Default**: `86400`; **Minimum**: `2700`
- `ProviderComposedIdentifier` (string) *(required)*: The URL filter control provider identifier. This string identifies the filter data provider when the filter starts running. Required when Enabled is true.

  In iOS, the identifier is a bundle ID, for example, “com.example.app”.

  In macOS, the identifier is a composed identifier. The format of the composed identifier is “Bundle-ID {Designated-Requirement}”. “Bundle-ID” is the bundle identifier string of the provider. “Designated-Requirement” is the designated requirement string the device uses to match the code signature of the provider. For example, “com.example.app {anchor apple generic}”. The format of the designated requirement is defined in [Inside Code Signing Requirements](../Technotes/tn3127-inside-code-signing-requirements.md).


---

*[View on Apple Developer](https://developer.apple.com/documentation/devicemanagement/webcontentfilterpluginfilter_urls_parametersobject)*
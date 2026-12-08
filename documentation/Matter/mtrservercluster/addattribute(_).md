# addAttribute(_:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Add an attribute to the cluster.  This can only be done before the endpoint the cluster is a part of has been added to a controller.

**Availability**:
- iOS 17.6+
- iPadOS 17.6+
- Mac Catalyst 17.6+
- macOS 14.6+
- tvOS 17.6+
- visionOS 1.0+
- watchOS 10.6+

## Declaration

```swift
func addAttribute(_ attribute: MTRServerAttribute) -> Bool
```

```objc
- (BOOL) addAttribute:(MTRServerAttribute *) attribute;
```

## Discussion

The attribute must not have the same attribute ID as another attribute in this cluster.

The attribute must not already be added to another cluster.

If this cluster is the Descriptor cluster (id MTRClusterIDTypeDescriptorID), it must not define any values for DeviceTypeList, ServerList, ClientList, PartsList; those values will be determined automatically.

For all clusters, the global AttributeList, AcceptedCommandList, GeneratedCommandList attributes will be determined automatically and must not be included in the attributes added on the cluster.

For all clusters, the FeatureMap attribute will be assumed to be 0 unless otherwise specified and may be omitted from the attributes added to the cluster.

For all clusters, ClusterRevision will be determined automatically based on this object’s clusterRevision property, and must not be explicitly added to the cluster.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrservercluster/addattribute(_:))*
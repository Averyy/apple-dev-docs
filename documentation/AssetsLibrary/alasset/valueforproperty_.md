# valueForProperty:

**Framework**: Assets Library  
**Kind**: method  
**Role**: Instance Method

Returns the value for a given property.

## Declaration

```objc
- (id) valueForProperty:(NSString *) property;
```

## Return Value

The value for `property`. If `property` is not a valid key, returns [`ALErrorInvalidProperty`](../alerrorinvalidproperty.md).

## Parameters

- `property`: The property for which you want the value. For valid keys, see [Property keys](../property-keys.md).

## See Also

### Asset properties
- [editable](./editable.md)
  Indicates whether the asset is editable.
- [originalAsset](./originalasset.md)
  The original version of the asset.


---

*[View on Apple Developer](https://developer.apple.com/documentation/assetslibrary/alasset/valueforproperty:)*
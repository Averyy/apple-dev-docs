# editable

**Framework**: Assets Library  
**Kind**: property  
**Role**: Instance Property

Indicates whether the asset is editable.

## Declaration

```objc
@property (nonatomic, readonly, getter=isEditable) BOOL editable;
```

## Discussion

The property value is [`true`](../../Swift/true.md) if the application is able to edit the asset, and [`false`](../../Swift/false.md) if the application is not able to edit the asset. Applications are only allowed to edit assets that they originally wrote.

## See Also

### Asset properties
- [- valueForProperty:](./valueforproperty_.md)
  Returns the value for a given property.
- [originalAsset](./originalasset.md)
  The original version of the asset.


---

*[View on Apple Developer](https://developer.apple.com/documentation/assetslibrary/alasset/editable)*
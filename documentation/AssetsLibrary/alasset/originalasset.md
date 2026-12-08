# originalAsset

**Framework**: Assets Library  
**Kind**: property  
**Role**: Instance Property

The original version of the asset.

## Declaration

```objc
@property (nonatomic, readonly) ALAsset * originalAsset;
```

## Discussion

The property value is the original asset if the receiver was saved as a modified version of an asset. The property value is `nil` if the asset was not saved as a modified version of another asset.

## See Also

### Asset properties
- [- valueForProperty:](./valueforproperty_.md)
  Returns the value for a given property.
- [editable](./editable.md)
  Indicates whether the asset is editable.


---

*[View on Apple Developer](https://developer.apple.com/documentation/assetslibrary/alasset/originalasset)*
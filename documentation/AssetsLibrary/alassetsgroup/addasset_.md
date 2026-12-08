# addAsset:

**Framework**: Assets Library  
**Kind**: method  
**Role**: Instance Method

Adds an existing asset to the receiver.

## Declaration

```objc
- (BOOL) addAsset:(ALAsset *) asset;
```

## Return Value

[`true`](../../Swift/true.md) if `asset` was added successfully, otherwise [`false`](../../Swift/false.md).

## Discussion

The method may fail (return [`false`](../../Swift/false.md)) if the group is not editable, or if the asset could not be added to the group.

You should check the [`editable`](./editable.md) property of the group to see if it is possible to add an asset to the group.

## Parameters

- `asset`: The asset to add to the receiver.

## See Also

### Adding assets
- [editable](./editable.md)
  Indicates whether the application can edit the group.


---

*[View on Apple Developer](https://developer.apple.com/documentation/assetslibrary/alassetsgroup/addasset:)*
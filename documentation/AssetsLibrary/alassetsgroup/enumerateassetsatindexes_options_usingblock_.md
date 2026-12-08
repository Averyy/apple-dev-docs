# enumerateAssetsAtIndexes:options:usingBlock:

**Framework**: Assets Library  
**Kind**: method  
**Role**: Instance Method

Invokes a given block using each of the assets in the group at specified indexes.

## Declaration

```objc
- (void) enumerateAssetsAtIndexes:(NSIndexSet *) indexSet options:(NSEnumerationOptions) options usingBlock:(ALAssetsGroupEnumerationResultsBlock) enumerationBlock;
```

## Discussion

## Parameters

- `indexSet`: The indexes of the assets to enumerate.

  The index set must not specify any indexes exceeding [`numberOfAssets`](./numberofassets.md).
- `options`: Options for the enumeration.
- `enumerationBlock`: The block to invoke using each of the assets in the group at the indexes in `indexSet`.

## See Also

### Enumerating assets
- [- enumerateAssetsUsingBlock:](./enumerateassetsusingblock_.md)
  Invokes a given block using each of the assets in the group.
- [- enumerateAssetsWithOptions:usingBlock:](./enumerateassetswithoptions_usingblock_.md)
  Invokes a given block using each of the assets in the group.


---

*[View on Apple Developer](https://developer.apple.com/documentation/assetslibrary/alassetsgroup/enumerateassetsatindexes:options:usingblock:)*
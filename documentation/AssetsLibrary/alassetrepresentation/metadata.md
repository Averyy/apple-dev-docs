# metadata

**Framework**: Assets Library  
**Kind**: method  
**Role**: Instance Method

Returns a dictionary of dictionaries of metadata for the representation.

## Declaration

```objc
- (NSDictionary *) metadata;
```

## Return Value

A dictionary of dictionaries of metadata for the representation. Returns `nil` if the representation is one that the system cannot interpret.

## Discussion

The returned dictionary holds the same values that would be returned by [`CGImageSourceCopyPropertiesAtIndex(_:_:_:)`](../../ImageIO/cgimagesourcecopypropertiesatindex%28_,_,_%29.md).

## See Also

### Getting metadata
- [- UTI](./uti.md)
  Returns the representation’s UTI.


---

*[View on Apple Developer](https://developer.apple.com/documentation/assetslibrary/alassetrepresentation/metadata)*
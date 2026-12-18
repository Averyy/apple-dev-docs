# PassFields.AuxiliaryFields

**Framework**: Wallet Passes  
**Kind**: dictionary  
**Role**: Object

An object that represents the fields that display additional information on the front of a pass.

**Availability**:
- iOS 6.0+
- iPadOS 6.0+
- watchOS 1.0+

## Declaration

```
object PassFields.AuxiliaryFields
```

## Mentions

- [Creating a poster event pass using semantic tags](../creating-an-event-pass-using-semantic-tags.md)
- [Creating dynamic airline boarding passes by using semantic tags](../creating-dynamic-airline-boarding-passes-by-using-semantic-tags.md)
- [Supporting semantic tags in Wallet passes](../supporting-semantic-tags-in-wallet-passes.md)

## Discussion

Use this field to provide information that people might not need every time they use the pass.

Depending on the type of pass, you can interchange the auxiliary and secondary fields. Coupons, store cards, and generic passes with a square barcode can have a combined total of up to four secondary and auxiliary fields.

## Properties

- `row` (number): A number you use to add a row to the auxiliary field in an event ticket pass type. Set the value to `1` to add an auxiliary row. Each row displays up to four fields.

  **Allowed Values**: `0`, `1`

## Relationships

### Inherits From
- [PassFieldContent](../passfieldcontent.md)

## See Also

### Adding content to the front of a pass
- [object PassFields.PrimaryFields](./primaryfields-data.dictionary.md)
  An object that represents the fields that display the most important information on the front of a pass.
- [object PassFields.SecondaryFields](./secondaryfields-data.dictionary.md)
  An object that represents the fields that display supporting information on the front of a pass.
- [object PassFields.HeaderFields](./headerfields-data.dictionary.md)
  An object that represents the fields that display information at the top of a pass.


---

*[View on Apple Developer](https://developer.apple.com/documentation/walletpasses/passfields/auxiliaryfields-data.dictionary)*
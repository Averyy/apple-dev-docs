# DTD Node Kind Constants

**Framework**: Foundation  
**Role**: API Collection

Constants that specify the kind and subkind of DTD declaration represented by an DTD node object.

## Overview

You set the DTD-node kind using the [`dtdKind`](./xmldtdnode/dtdkind-swift.property.md) method.

## Topics

### Constants
- [XMLDTDNode.DTDKind.general](./xmldtdnode/dtdkind-swift.enum/general.md)
  Identifies a general entity declaration.
- [XMLDTDNode.DTDKind.parsed](./xmldtdnode/dtdkind-swift.enum/parsed.md)
  Identifies a parsed entity declaration.
- [XMLDTDNode.DTDKind.unparsed](./xmldtdnode/dtdkind-swift.enum/unparsed.md)
  Identifies an unparsed entity declaration.
- [XMLDTDNode.DTDKind.parameter](./xmldtdnode/dtdkind-swift.enum/parameter.md)
  Identifies a parameter entity declaration.
- [XMLDTDNode.DTDKind.predefined](./xmldtdnode/dtdkind-swift.enum/predefined.md)
  Identifies a predefined entity declaration.
- [XMLDTDNode.DTDKind.cdataAttribute](./xmldtdnode/dtdkind-swift.enum/cdataattribute.md)
  Identifies an attribute-list declaration with a `CDATA` (character data) value type.
- [XMLDTDNode.DTDKind.idAttribute](./xmldtdnode/dtdkind-swift.enum/idattribute.md)
  Identifies an attribute-list declaration with an `ID` value type (per-document unique element name).
- [XMLDTDNode.DTDKind.idRefAttribute](./xmldtdnode/dtdkind-swift.enum/idrefattribute.md)
  Identifies an attribute-list declaration with an `IDREF` value type (refers to element `ID` type).
- [XMLDTDNode.DTDKind.idRefsAttribute](./xmldtdnode/dtdkind-swift.enum/idrefsattribute.md)
  Identifies an attribute-list declaration with an `IDREFS` value type (refers to multiple elements of `ID` type).
- [XMLDTDNode.DTDKind.entityAttribute](./xmldtdnode/dtdkind-swift.enum/entityattribute.md)
  Identifies an attribute-list declaration with an `ENTITY` value type (refers to unparsed entity declared in document).
- [XMLDTDNode.DTDKind.entitiesAttribute](./xmldtdnode/dtdkind-swift.enum/entitiesattribute.md)
  Identifies an attribute-list declaration with an `ENTITIES` value type (refers to multiple unparsed entities declared elsewhere in document).
- [XMLDTDNode.DTDKind.nmTokenAttribute](./xmldtdnode/dtdkind-swift.enum/nmtokenattribute.md)
  Identifies an attribute-list declaration with a `NMTOKEN` value type (name token).
- [XMLDTDNode.DTDKind.nmTokensAttribute](./xmldtdnode/dtdkind-swift.enum/nmtokensattribute.md)
  Identifies an attribute-list declaration with a `NMTOKENS` value type (multiple name tokens)
- [XMLDTDNode.DTDKind.enumerationAttribute](./xmldtdnode/dtdkind-swift.enum/enumerationattribute.md)
  Identifies an attribute-list declaration with an enumeration value type (list of all possible values).
- [XMLDTDNode.DTDKind.notationAttribute](./xmldtdnode/dtdkind-swift.enum/notationattribute.md)
  Identifies an attribute-list declaration with a `NOTATION` value type (name of declared notation).
- [XMLDTDNode.DTDKind.undefinedDeclaration](./xmldtdnode/dtdkind-swift.enum/undefineddeclaration.md)
  Identifies an undefined element declaration.
- [XMLDTDNode.DTDKind.emptyDeclaration](./xmldtdnode/dtdkind-swift.enum/emptydeclaration.md)
  Identifies a declaration (`EMPTY`) of an empty element.
- [XMLDTDNode.DTDKind.anyDeclaration](./xmldtdnode/dtdkind-swift.enum/anydeclaration.md)
  Identifies an `ANY` element declaration.
- [XMLDTDNode.DTDKind.mixedDeclaration](./xmldtdnode/dtdkind-swift.enum/mixeddeclaration.md)
  Identifies a declaration of an element with mixed content (`(#PCDATA | child)`).
- [XMLDTDNode.DTDKind.elementDeclaration](./xmldtdnode/dtdkind-swift.enum/elementdeclaration.md)
  Identifies a declaration of an element with child elements.

## See Also

### Constants
- [XMLDTDNode.DTDKind](./xmldtdnode/dtdkind-swift.enum.md)
  The type defined for the constants that specify the kind and subkind of DTD declaration represented by an `NSXMLDTDNode` object. You set the DTD-node kind using the [`dtdKind`](./xmldtdnode/dtdkind-swift.property.md) method.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/dtd_node_kind_constants)*
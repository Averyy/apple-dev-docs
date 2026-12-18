# IntentDialog

**Framework**: App Intents  
**Kind**: struct  
**Role**: Structure

The text you want the system to display, or speak, when requesting a value, asking for disambiguation, or confirming an action.

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.0+
- macOS 13.0+
- tvOS 16.0+
- visionOS
- watchOS 9.0+

## Declaration

```swift
struct IntentDialog
```

## Mentions

- [Creating your first app intent](./creating-your-first-app-intent.md)
- [Displaying static and interactive snippets](./displaying-static-and-interactive-snippets.md)
- [Returning results and dialogues from an app intent](./returning-results-and-dialogues-from-an-app-intent.md)

## Overview

When someone performs an action with Siri AI that invokes your app intent, the system might not display the `IntentDialog` you return as an intent result.

## Topics

### Creating a dialog
- [init(LocalizedStringResource)](./intentdialog/init%28_%29.md)
  The text you want the system to display, or speak, when requesting a value, asking for disambiguation, or confirming an action.
- [init(full: LocalizedStringResource, supporting: LocalizedStringResource)](./intentdialog/init%28full,supporting%29.md)
  The text you want the system to display, or speak, when requesting a value, asking for disambiguation, or confirming an action.
- [init(full: LocalizedStringResource, systemImageName: String)](./intentdialog/init%28full,systemimagename%29.md)
  The text you want the system to display, or speak, when requesting a value, asking for disambiguation, or confirming an action.
- [init(full: LocalizedStringResource, supporting: LocalizedStringResource, systemImageName: String)](./intentdialog/init%28full,supporting,systemimagename%29.md)
  The text you want the system to display, or speak, when requesting a value, asking for disambiguation, or confirming an action.

## Relationships

### Conforms To
- [ExpressibleByExtendedGraphemeClusterLiteral](../Swift/expressiblebyextendedgraphemeclusterliteral.md)
- [ExpressibleByStringInterpolation](../Swift/expressiblebystringinterpolation.md)
- [ExpressibleByStringLiteral](../Swift/expressiblebystringliteral.md)
- [ExpressibleByUnicodeScalarLiteral](../Swift/expressiblebyunicodescalarliteral.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Results
- [Returning results and dialogues from an app intent](./returning-results-and-dialogues-from-an-app-intent.md)
  Provide a result that tells people what your app intent did and shares its output with other actions.
- [protocol IntentResult](./intentresult.md)
  A type that contains the result of performing an action, and includes optional information to deliver back to the initiator.
- [struct IntentResultContainer](./intentresultcontainer.md)
  An object that represents the output of a completed intent.
- [protocol ProvidesDialog](./providesdialog.md)
  The result of performing an action that delivers a dialog back to the initiator of the action.
- [protocol ReturnsValue](./returnsvalue.md)
  The result of performing an action that delivers a value back to the initiator.
- [protocol ShowsSnippetView](./showssnippetview.md)
  The result of performing an action that delivers a view back to the initiator of the action.
- [protocol ResultsCollection](./resultscollection.md)
  A protocol representing a collection of returned items with support for sectioning.
- [protocol OpensIntent](./opensintent.md)
  A result type that indicates your app intent returns another app intent.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appintents/intentdialog)*
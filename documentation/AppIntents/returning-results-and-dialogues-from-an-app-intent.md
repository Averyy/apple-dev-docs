# Returning results and dialogues from an app intent

**Framework**: App Intents  
**Role**: Article

Provide a result that tells people what your app intent did and shares its output with other actions.

## Overview

When your app intent finishes running, it returns a result that confirms it succeeded. The result can also include optional content, such as a dialogue that tells people what happened, a value that provides input to other actions, or a snippet that shows a custom view with the result.

You declare the kinds of content your app intent returns, and then create a result that includes them. Your app intent can also return another app intent for the system to run next.

> **Note**: The system doesn’t always display your dialogue or snippet; for example, when Siri performs your app intent, it might summarize what it did instead. Include the details people need in the value you return.

## Provide a dialogue

A dialogue confirms what your app intent did. Add [`ProvidesDialog`](./providesdialog.md) to the return type of your app intent’s [`perform()`](./appintent/perform%28%29.md) method. Then return the dialogue as a string, which Swift converts to an [`IntentDialog`](./intentdialog.md). Based on how the person runs the app intent, the system speaks or displays the dialogue you return. For example, when someone uses Siri with AirPods or on HomePod, there’s no screen, so the system speaks the dialogue.

The following code gives a pet a treat using the app’s `PetDatabase` type and returns a dialogue that confirms it:

```swift
struct GiveTreatIntent: AppIntent {
    static let title: LocalizedStringResource = "Give a Treat"
    static let description: IntentDescription = "Gives the current pet a treat."

    func perform() async throws -> some IntentResult & ProvidesDialog {
        // Give the current pet a treat.
        let database = PetDatabase()
        let pet = try await database.currentPet()
        try await database.dispenseTreat(for: pet)

        // Return a dialogue with the name of the pet that got a treat.
        return .result(dialog: "\(pet.name) got a treat.")
    }
}
```

For more information about creating an app intent and its [`perform()`](./appintent/perform%28%29.md) method, see [Creating your first app intent](./creating-your-first-app-intent.md).

## Return a value

When you return a value, other actions can use your app intent’s output. For example, the value can be the input to the next step of a shortcut in the Shortcuts app, or to a later action when Siri performs a request that takes several steps. Add [`ReturnsValue`](./returnsvalue.md) to the return type and specify the type of the value. The value can be a type the framework supports, such as `String` or `Int`, or an [`AppEntity`](./appentity.md) that represents your app’s content. Combine result types with `&`, in any order. For example, the following version of the [`perform()`](./appintent/perform%28%29.md) method gets the pet from the app’s database, then returns it as the app’s `PetEntity` type along with a dialogue:

```swift
func perform() async throws -> some IntentResult & ReturnsValue<PetEntity> & ProvidesDialog {
    // Give the current pet a treat and then get the updated pet.
    let database = PetDatabase()
    try await database.dispenseTreat(for: database.currentPet())
    let pet = try await database.currentPet()

    // Return the pet so other actions can use it, along with a dialogue.
    return .result(
        value: PetEntity(pet),
        dialog: "\(pet.name) got a treat."
    )
}
```

Your app intent can also return another app intent for the system to run next, such as one that opens the item it creates. Add [`OpensIntent`](./opensintent.md) to the return type and pass an app intent to [`result(value:opensIntent:)`](./intentresult/result%28value,opensintent%29-8v5op.md). For example, the following replaces the return statement to also return the app’s `OpenPetIntent`. This [`OpenIntent`](./openintent.md) shows the pet in the app and uses the pet as its target:

```swift
return .result(
    value: PetEntity(pet),
    opensIntent: OpenPetIntent(target: PetEntity(pet)),
    dialog: "\(pet.name) got a treat."
)
```

## Add a snippet to the result

A snippet displays a custom view with the result. Add [`ShowsSnippetView`](./showssnippetview.md) to the return type and pass a SwiftUI view to the `view` parameter of [`result(value:dialog:view:)`](./intentresult/result%28value,dialog,view%29.md). The following example returns a `TreatSnippetView` that shows the pet’s treat count:

```swift
func perform() async throws -> some IntentResult & ReturnsValue<PetEntity> & ProvidesDialog & ShowsSnippetView {
    // Give the current pet a treat and then get the updated pet.
    let database = PetDatabase()
    try await database.dispenseTreat(for: database.currentPet())
    let pet = try await database.currentPet()

    // Return the pet and a dialogue along with the snippet view.
    return .result(
        value: PetEntity(pet),
        dialog: "\(pet.name) got a treat.",
        view: TreatSnippetView(pet: pet)
    )
}
```

For more information about building static and interactive snippets, see [Displaying static and interactive snippets](./displaying-static-and-interactive-snippets.md).

> **Note**: A snippet you return with a result is different from a *card snippet*, which is a custom view that an app entity provides for its content. The system can show an entity’s card whenever it presents the entity, such as in a Siri response. For more information about card snippets, see [Presenting an entity as a card snippet](./presenting-an-entity-as-a-card-snippet.md).

## Adapt the dialogue to the snippet

When the system displays a snippet, the dialogue doesn’t need to repeat what the snippet shows. Use [`init(full:supporting:)`](./intentdialog/init%28full,supporting%29.md) to provide two versions of the dialogue. The full version describes the outcome on its own. The shorter supporting version can appear with the snippet. The system chooses which version to use. The following example replaces the return statement from the previous section. It keeps the original dialogue as the supporting version and adds the treat count to the full version:

```swift
// Create a dialogue with full and supporting versions.
let dialog = IntentDialog(
    full: "\(pet.name) got a treat. That's \(pet.treatsToday) today.",
    supporting: "\(pet.name) got a treat."
)

return .result(
    value: PetEntity(pet),
    dialog: dialog,
    view: TreatSnippetView(pet: pet)
)
```

## Provide useful results for Siri summaries

When someone uses Siri to perform an action that invokes your app intent, the system might not display your dialogue or snippet. Instead, Siri summarizes the actions it performs. Include the information that people need in the value you return, so the dialogue or snippet isn’t the only place with this information. For example, `PetEntity` includes the pet’s treat count so Siri can describe it.

Siri relies on titles and descriptions to understand your custom content. It also uses them when it includes your content in responses. Provide a title and description for your app intent and for each property of the app entities it returns. A clear [`displayRepresentation`](./instancedisplayrepresentable/displayrepresentation.md), which describes how the system shows an entity, can also help Siri describe your app entities.

The following example describes the treat count and shows it in the subtitle:

```swift
struct PetEntity: AppEntity {
    // ...

    @Property(title: "Name", description: "The pet's name.")
    var name: String

    @Property(title: "Treats Today", description: "The number of treats the pet got today.")
    var treatsToday: Int

    var displayRepresentation: DisplayRepresentation {
        DisplayRepresentation(
            title: "\(name)",
            subtitle: "\(treatsToday) treats today"
        )
    }
}
```

For more information about providing titles and descriptions for Siri, see [Bringing custom actions and content to Siri](./bringing-custom-actions-and-content-to-siri.md).

## See Also

### Results
- [protocol IntentResult](./intentresult.md)
  A type that contains the result of performing an action, and includes optional information to deliver back to the initiator.
- [struct IntentDialog](./intentdialog.md)
  The text you want the system to display, or speak, when requesting a value, asking for disambiguation, or confirming an action.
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

*[View on Apple Developer](https://developer.apple.com/documentation/appintents/returning-results-and-dialogues-from-an-app-intent)*
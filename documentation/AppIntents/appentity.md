# AppEntity

**Framework**: App Intents  
**Kind**: protocol  
**Role**: Protocol

An interface for making a custom type or app-specific concept discoverable by Apple Intelligence and experiences like Siri or the Shortcuts app.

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
protocol AppEntity : AppValue, DisplayRepresentable, Identifiable where Self == Self.ValueType, Self.ID : EntityIdentifierConvertible, Self.ID : Sendable
```

## Mentions

- [Defining app entities for your custom data types](./defining-app-entities-for-your-custom-data-types.md)
- [Making app entities available in Spotlight](./making-app-entities-available-in-spotlight.md)
- [Adding parameters to an app intent](./adding-parameters-to-an-app-intent.md)
- [Responding to the Action button on Apple Watch Ultra](./actionbuttonarticle.md)
- [Getting started with the App Intents framework](./getting-started-with-the-app-intents-framework.md)
- [Providing contextual cues to Apple Intelligence and Siri](./providing-contextual-cues-to-apple-intelligence-and-siri.md)
- [Returning results and dialogues from an app intent](./returning-results-and-dialogues-from-an-app-intent.md)

## Overview

To use a data model object to app intents, update it to conform to the `AppEntity` protocol. Declare properties using the `@Property` property wrapper to make them visible to the system. The following example from the [Accelerating app interactions with App Intents](./acceleratingappinteractionswithappintents.md) sample app shows a data model for a trail:

```swift
struct TrailEntity: AppEntity {
    // Provide the system with the interface required to query `TrailEntity` structures.
    static let defaultQuery = TrailEntityQuery()

    // The system requires the `AppEntity` identifier to be unique and persistant because the system may save it in a shortcut.
    var id: Trail.ID

    @Property var name: String

    @Property(title: "Region")
    var regionDescription: String

    @Property var trailLength: Measurement<UnitLength>

    var imageName: String

    var currentConditions: String

    /**
    Information on how to display the entity to people — for example, a string like the trail name. Include the optional subtitle
    and image for a visually rich display.
    */
    var displayRepresentation: DisplayRepresentation {
        DisplayRepresentation(title: "\(name)",
                              subtitle: "\(regionDescription)",
                              image: DisplayRepresentation.Image(named: imageName))
    }

    init(trail: Trail) {
        self.id = trail.id
        self.imageName = trail.featuredImage
        self.currentConditions = trail.currentConditions
        self.name = trail.name
        self.regionDescription = trail.regionDescription
        self.trailLength = trail.trailLength
    }
}

extension TrailEntity: URLRepresentableEntity {
    static var urlRepresentation: URLRepresentation {
        // Use string interpolation to fill values from your entity necessary for constructing the universal link URL.
        // This example URL uses the unique and persistant identifier for the `TrailEntity` in the URL.
        "https://example.com/trail/\(.id)/details"
    }
}
```

It is up to you whether you want to conform to the `AppEntity` protocol directly on the data models of your app, or if you create data models specific to your app intents implementation. In many cases, it’s a good idea to create models specific to app intents that shadow your app data models to keep entities separate from the rest of your app’s logic.

> ❗ **Important**: `AppEntity` instances have a total size limit of 10 MB, including all child properties and their values. If your entity exceeds this limit, the system throws an exception, and your app might crash. To reduce the size of your app entity, use the `@DeferredProperty` property wrapper. For more information, see [Defining app entities for your custom data types](./defining-app-entities-for-your-custom-data-types.md).

## Topics

### Specifying properties
- [AppEntity.Property](./appentity/property.md)
### Making the entity queryable
- [static var defaultQuery: Self.DefaultQuery](./appentity/defaultquery-4khg7.md)
  The default query to use to retrieve entity property instances.
- [associatedtype DefaultQuery : EntityQuery](./appentity/defaultquery-swift.associatedtype.md)
- [static var defaultResolverSpecification: EmptyResolverSpecification<Self>](./appentity/defaultresolverspecification-2dpf2.md)
- [static var defaultResolverSpecification: some ResolverSpecification](./appentity/defaultresolverspecification-589eq.md)
### URL representation
- [struct EntityURLRepresentation](./entityurlrepresentation.md)
  The type that provides the URL for an app entity.
### Ownership and sharing
- [struct EntityOwnership](./entityownership.md)
  A type that represents the ownership and sharing characteristics of an app entity.
### Type Aliases
- [AppEntity.ValueRepresentation](./appentity/valuerepresentation.md)
  A type alias for `IntentValueRepresentation`, providing a convenient way to define transfer representations that convert between app entities and system intent values.
### Type Properties
- [static var authenticationPolicy: IntentAuthenticationPolicy](./appentity/authenticationpolicy.md)
  The authentication policy to enforce when the system accesses this entity.
### Default Implementations
- [Identifiable Implementations](./appentity/identifiable-implementations.md)

## Relationships

### Inherits From
- [AppValue](./appvalue.md)
- [CustomLocalizedStringResourceConvertible](../Foundation/customlocalizedstringresourceconvertible.md)
- [DisplayRepresentable](./displayrepresentable.md)
- [Identifiable](../Swift/identifiable.md)
- [InstanceDisplayRepresentable](./instancedisplayrepresentable.md)
- [PersistentlyIdentifiable](./persistentlyidentifiable.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)
- [TypeDisplayRepresentable](./typedisplayrepresentable.md)
### Inherited By
- [AssistantEntity](./assistantentity.md)
- [AssistantSchemaEntity](./assistantschemaentity.md)
- [FileEntity](./fileentity.md)
- [GenerableEntity](./generableentity.md)
- [IndexedEntity](./indexedentity.md)
- [OwnershipProvidingEntity](./ownershipprovidingentity.md)
- [SnippetRepresentableEntity](./snippetrepresentableentity.md)
- [SyncableEntity](./syncableentity.md)
- [TransientAppEntity](./transientappentity.md)
- [URLRepresentableEntity](./urlrepresentableentity.md)
- [UniqueAppEntity](./uniqueappentity.md)

## See Also

### App entity types
- [protocol FileEntity](./fileentity.md)
  An entity that refers to a document or other file.
- [protocol IndexedEntity](./indexedentity.md)
  An interface that allows you to include an entity in your app’s Spotlight index.
- [protocol SyncableEntity](./syncableentity.md)
  An interface that indicates your entity has an identifier that’s consistent across devices.
- [protocol TransientAppEntity](./transientappentity.md)
  A type that represents a transient model object which exposes its interface to App Intents via properties. Note that `TransientAppEntity` types are not meant to be queried.
- [protocol UniqueAppEntity](./uniqueappentity.md)
  An AppEntity subtype for entities that only have a single instance.
- [protocol OwnershipProvidingEntity](./ownershipprovidingentity.md)
  A type that provides the system with ownership and sharing context for an app entity.
- [macro UnionValue()](./unionvalue%28%29.md)
- [protocol AppUnionValue](./appunionvalue.md)
  A protocol that provides nominal type identity and metadata for union values.
- [protocol AppUnionValueCasesProviding](./appunionvaluecasesproviding.md)
  A protocol for the cases enumeration of an `AppUnionValue`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appintents/appentity)*
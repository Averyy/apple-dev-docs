# Creating dynamic airline boarding passes by using semantic tags

**Framework**: Wallet Passes  
**Role**: Article

Provide live and interactive passenger information by adding machine-readable data to boarding passes.

## Overview

In iOS 26 or later and watchOS 26 or later, you can give passengers up-to-date flight information on their airline boarding pass in Wallet. Wallet uses semantic tags, or objects that contain machine-readable metadata the system uses, to offer a pass and suggest related actions. Add these semantic tags to boarding passes in Wallet to show flight status, gate changes, and baggage information, and to offer interactive features, without requiring a push notification for each change.

![An image of a mock boarding pass that uses semantic tags.](https://developer.apple.com/tutorials/images/com.apple.walletpasses/airline-boarding-pass-semantic@2x.png)

To display a boarding pass that uses semantic tags, make these changes to `pass.json`:

- Add `semanticBoardingPass` to the `preferredStyleSchemes`.
- Set the `transitType` in the `boardingPass` top-level style dictionary to `PKTransitTypeAir`. For more information, see [`Pass.BoardingPass`](./pass/boardingpass-data.dictionary.md).
- Provide the required semantic tags to populate the pass face and the pass details.

Several required tags use codes from the International Air Transport Association (IATA), the airline industry’s standard for identifying airlines, airports, and flights, and time zone names from the Internet Assigned Numbers Authority (IANA) Time Zone Database.

## Enable automatic features

When a boarding pass includes all of the 12 required semantic tags, detailed in the [Add the required semantic tags](./creating-dynamic-airline-boarding-passes-by-using-semantic-tags.md#Add-the-required-semantic-tags) section below, the following features are available without any additional configuration:

- **Live flight tracking**: Gate, terminal, time, and status information from the live flight data. Wallet shows gate changes, delays, and schedule updates on the pass without push notifications from the airline.
- **Live Activity on the Lock Screen and in the Dynamic Island**: Flight status updates on the Lock Screen and in the Dynamic Island, based on the current phase of the journey, from before departure through baggage claim.
- **Share Flight Tracker**: A way for passengers to share their flight from Wallet through Messages. The recipient receives their own Live Activity, and doesn’t need an app on their device.
- **Maps tile**: A departure airport placecard that also appears for the arrival city after landing. With optional location coordinates, it also provides gate navigation, lounge navigation, and a departure city guide.
- **Find My tile**: Luggage and item tracking through AirTag, accessible from the pass.
- **Apple Watch**: Terminal before departure, boarding group at the gate, and seat number during boarding.

## Set the preferred style scheme and style dictionary

The preferred style scheme is a top-level key that you provide. It takes an array of strings that correspond to schemes the system resolves into a style. Use the `semanticBoardingPass` scheme to create boarding passes that use semantic tags. Wallet recognizes this scheme and runs validation to designate the pass as using semantic tags, or falls back to the legacy boarding pass (`boardingPass`). For more information on `preferredStyleSchemes`, see [`Pass`](./pass.md).

The following example shows the preferred style scheme structure:

```json
"preferredStyleSchemes": [
  "semanticBoardingPass",
  "boardingPass"
]
```

Set `preferredStyleSchemes` at the top level of `pass.json`, and set `transitType` inside the `boardingPass` dictionary. Don’t place either key inside the `semantics` object.

The style dictionary determines the pass type. To provide the dynamic boarding pass experience, set the `transitType` to `PKTransitTypeAir` in the `boardingPass` top-level style dictionary key. Use the semantic boarding pass style only for airline boarding passes. For the full list of transit type values, see [`Pass.BoardingPass`](./pass/boardingpass-data.dictionary.md).

## Control the Lock Screen and Live Activity

Boarding passes that use semantic tags feature an upgraded Lock Screen experience that replaces the legacy relevancy banner with a Live Activity that gives passengers easy access to the latest information about their flight. Wallet automatically starts the Live Activity unless an associated app is installed on the passenger’s device and supports Live Activities. Live Activity always uses Wallet’s live flight data. For more information about Live Activities, see [Live Activities](../WidgetKit/liveactivities-collection.md).

Some of the information about a flight you can provide includes:

- **Live flight data**: This is the flight status that Wallet gets for the flight on your pass, separately from any pass updates you push. It includes the gate, terminal, schedule, and status, and it’s the only source of the arrival baggage claim carousel. Wallet matches the flight using the tags that identify it, and the live flight data doesn’t include passenger-specific details, such as the passenger name and seat. When live flight data and a value you provide differ, Wallet shows the live flight data on the pass face, unless you exclude the field, and always shows it in the Live Activity.

To include this flight data in Wallet:

- Provide the `airlineCode`, `flightNumber`, `airportCode`, and `originalDate` tags so Wallet can identify the flight to which the pass belongs. With these tags, Wallet subscribes to flight updates and offers Share Flight Tracker, which lets passengers share flight information from Wallet through Messages or by bringing two iPhone devices close together. Passengers choose whether to share their flight information.
- Provide `relevantDates` so the pass qualifies for Lock Screen relevancy. When live flight data is available, Wallet automatically determines relevancy timing from the flight data. When live flight data isn’t available, the pass falls back to the dates you provide in `relevantDates`. If you provide neither source of relevance data, the pass doesn’t appear on the Lock Screen, and the Live Activity doesn’t launch.

To handle competing versions and operational requirements of airlines for Live Activities:

- List your App Store Identifier (`Adam ID`) in the `associatedStoreIdentifiers` array in the `pass.json` file of the boarding pass, if an airline app provides its own Live Activity for the flight. In this case, Wallet doesn’t start its own Live Activity, so the passenger doesn’t see two competing versions. Wallet displays a legacy Lock Screen relevancy notification instead, and the passenger can relaunch the Wallet Live Activity from the pass details.
- Add a root-level `liveDataConfiguration` object to the pass and list those fields in its `excludedSemantics` array, if an airline has operational requirements to display specific values for certain fields rather than the live flight data values. For each field you list, Wallet displays the value from `pass.json` exactly as you provide it and doesn’t update it. Wallet continues to update any field you don’t list with live data.

The following example shows how to exclude semantic tags from `liveDataConfiguration`:

```json
{
  "semantics": {
    "departureGate": "16",
    "departureTerminal": "7"
  },
  "liveDataConfiguration": {
    "excludedSemantics": [
      "departureGate",
      "departureTerminal"
    ]
  }
}
```

> **Note**: `liveDataConfiguration` is available in iOS 26.1 or later and affects only the pass face. The Live Activity always uses Wallet’s live flight data, regardless of this setting.

## Add the required semantic tags

Create the semantic boarding pass style by providing the required semantic tags in this section. These tags identify the flight and establish the baseline route, schedule, and passenger information that Wallet needs to render a boarding pass in the semantic style. If you omit any of the tags, your pass falls back to the legacy boarding pass style. For more information on semantic tags, see [Supporting semantic tags in Wallet passes](./supporting-semantic-tags-in-wallet-passes.md) and [`SemanticTags`](./semantictags.md), which lists every semantic tag you can use on a boarding pass.

The following diagram shows a boarding pass and its semantic tags:

![An image of a mock boarding pass with a semantic tag diagram.](https://developer.apple.com/tutorials/images/com.apple.walletpasses/pass-fields-layout-airline-boarding-pass-semantic@2x.png)

The `airlineCode`, `flightNumber`, `departureAirportCode`, and `destinationAirportCode` tags only apply to airline boarding passes. The other required tags apply to any type of boarding pass. After you set `originalArrivalDate`, `originalBoardingDate`, and `originalDepartureDate`, don’t change them; use the matching `current*` tags, such as `currentArrivalDate`, to reflect updates.

Provide all 12 of the following tags:

- `airlineCode`
- `flightNumber`
- `departureAirportCode`
- `departureCityName`
- `departureLocationTimeZone`
- `destinationAirportCode`
- `destinationCityName`
- `destinationLocationTimeZone`
- `originalArrivalDate`
- `originalBoardingDate`
- `originalDepartureDate`
- `passengerName`

For a description of each tag, see [`SemanticTags`](./semantictags.md).

> ❗ **Important**: `departureLocationTimeZone` and `destinationLocationTimeZone` must be IANA time zone identifiers, such as `America/Los_Angeles`. See the [IANA Time Zone Database](https://www.iana.org/time-zones) for the full list. If a required semantic tag is missing, Wallet shows the legacy boarding pass layout.

After your pass meets these requirements, you can optimize the passenger’s experience by adding badges to highlight travel attributes and ticket add-ons.

## Support devices without semantic tags

To make your pass backward compatible, continue to provide the [`PassFields.PrimaryFields`](./passfields/primaryfields-data.dictionary.md), [`PassFields.SecondaryFields`](./passfields/secondaryfields-data.dictionary.md), [`PassFields.AuxiliaryFields`](./passfields/auxiliaryfields-data.dictionary.md), and [`PassFields.HeaderFields`](./passfields/headerfields-data.dictionary.md) so the system presents the legacy boarding pass style, if necessary. Boarding passes that use semantic tags add keys and assets to the existing [`PKPass`](../PassKit/pkpass.md) bundle that legacy boarding passes use. If you can’t use semantic tags, Wallet falls back to the legacy boarding pass, so you can update a legacy boarding pass by adding semantic tags to it. Because boarding passes that use semantic tags build on the legacy pass bundle, Wallet automatically generates a device experience for iOS and watchOS.

![An image of a legacy boarding pass with the pass fields outlined.](https://developer.apple.com/tutorials/images/com.apple.walletpasses/pass-fields-layout-airline-boarding-pass@2x.png)

When someone adds a pass to a device, that pass automatically syncs to all devices that share the same Apple Account. When a device that runs iOS 26 or later, or watchOS 26 or later, syncs a pass to a device that doesn’t support semantic tags, Wallet recognizes the pass as a legacy boarding pass. The following table describes the possible outcomes:

| Scenario | Result |
| --- | --- |
| Legacy fields aren’t present. | There’s no content on the pass. |
| Legacy fields are present but invalid. | Wallet doesn’t add the pass on any device. |
| Legacy fields are present and valid. | Wallet shows a fully populated legacy boarding pass. |

If someone adds a pass to an unsupported device and syncs it to a device that runs iOS 26 or later, or watchOS 26 or later, Wallet displays the semantic boarding pass information after you meet the minimum requirements by setting the top-level style dictionary and adding the required semantic tags. If you don’t meet the requirements, Wallet displays a boarding pass in the legacy style.

Use Pass Designer to quickly preview the pass face and for more information on backwards compatibility. See [Creating a pass with Pass Designer](./creating-a-pass-with-pass-designer.md) for more information.

## Add passes to Wallet automatically

When check-in completes in your airline app, call [`addPasses(_:withCompletionHandler:)`](../PassKit/pkpasslibrary/addpasses%28_,withcompletionhandler%29.md) on [`PKPassLibrary`](../PassKit/pkpasslibrary.md) to add the boarding pass to the passenger’s Wallet without requiring them to tap Add to Wallet. The following example adds a boarding pass and handles each possible result:

```swift
import PassKit

func addBoardingPass(passData: Data) async throws {
    let pass = try PKPass(data: passData)
    let status = await PKPassLibrary().addPasses([pass])

    switch status {
    case .didAddPasses:
        // The pass is in Wallet.
        break
    case .shouldReviewPasses:
        // The passenger asked to review the pass first. Present a
        // PKAddPassesViewController initialized with the pass.
        break
    case .didCancelAddPasses:
        // The passenger declined.
        break
    @unknown default:
        break
    }
}
```

Without the background add-passes capability, the system asks the passenger to allow your app to add passes to Wallet the first time your app calls `addPasses`. The passenger can allow the pass, or choose to review it first. If the passenger chooses to review it, the call returns `.shouldReviewPasses`, and you must present a [`PKAddPassesViewController`](../PassKit/pkaddpassesviewcontroller.md) initialized with the pass so the passenger can add it manually.

In iOS 26 or later and watchOS 26 or later, request [`PKPassLibrary.Capability.backgroundAddPasses`](../PassKit/pkpasslibrary/capability/backgroundaddpasses.md) to add passes to Wallet automatically, without prompting the passenger to review or confirm each pass. Check the current status with [`authorizationStatus(for:)`](../PassKit/pkpasslibrary/authorizationstatus%28for%29.md) and ask for permission with [`requestAuthorization(for:completion:)`](../PassKit/pkpasslibrary/requestauthorization%28for,completion%29.md). The system stores the passenger’s decision for your app, and the authorization status reports it as `notDetermined`, `denied`, `authorized`, or `restricted`. For example, request the capability when the passenger starts check-in so you know the result before check-in completes:

```swift
func requestBackgroundAddAccess() async -> Bool {
    let library = PKPassLibrary()
    var status = library.authorizationStatus(for: .backgroundAddPasses)

    if status == .notDetermined {
        status = await library.requestAuthorization(for: .backgroundAddPasses)
    }
    return status == .authorized
}
```

If the passenger denies the request, or the status is `restricted`, present the pass for review with a [`PKAddPassesViewController`](../PassKit/pkaddpassesviewcontroller.md) or offer Add to Wallet instead.

Adding a pass this way requires the passenger to install the airline app on their device. Web-based and email distribution continue to use the standard `.pkpass` file approach. For more information on distributing passes, see [Distributing and updating a pass](./distributing-and-updating-a-pass.md).

## See Also

### Boarding passes
- [object Pass.BoardingPass](./pass/boardingpass-data.dictionary.md)
  An object that represents the groups of fields that display the information for a boarding pass.
- [object SemanticTags](./semantictags.md)
  An object that contains machine-readable metadata the system uses to offer a pass and suggest related actions.
- [object SemanticTagType](./semantictagtype.md)
  A compilation of data object types for semantic tags.


---

*[View on Apple Developer](https://developer.apple.com/documentation/walletpasses/creating-dynamic-airline-boarding-passes-by-using-semantic-tags)*
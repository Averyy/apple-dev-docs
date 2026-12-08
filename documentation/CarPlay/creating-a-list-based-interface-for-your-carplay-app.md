# Creating a list-based interface for your CarPlay app

**Framework**: CarPlay  
**Role**: Article

Display content as a scrollable list of rows, and configure each row with a single item or multiple items.

## Overview

Lists are a common and versatile way to organize and display your app’s data in CarPlay. A list interface displays one or more rows in a scrollable list, and each row contains one or more data elements. Display a list interface if you already store your app’s data in an array, or when you want to add hierarchical navigation to your app. For example, set the root template of your interface to a list of high-level topics and push additional lists to navigate deeper into each topic.

You create a list interface using the [`CPListTemplate`](./cplisttemplate.md) type, and you configure it with one or more rows of content. Lists contain only one column of rows, divided into one or more sections. A simple row displays a single element with a title and image, but more complex rows can display multiple elements and create grid-like appearances. To focus on a particular row or element, add an optional header to the list to display the item’s details.

![An illustration that shows a list template in a CarPlay app. The list contains a header and a section with two rows.](https://developer.apple.com/tutorials/images/com.apple.carplay/overview@2x.png)

## Choose the presentation style for your items

The rows in a list can adopt one of several presentation styles, and you can mix rows with different styles throughout the list. Each presentation style changes the content and appearance of the row, so choose styles based on your content. For example, the [`CPListItem`](./cplistitem.md) type fills the entire row with the title, subtitle, and image for a single data item, as shown in the following illustration. The row also has space for an accessory image on the trailing edge, which you can use to display SF Symbols or other graphics.

![An illustration that shows a list interface with three rows of CPListItem types. Each row identifies where CarPlay displays the row's image, title, subtitle, and accessory image.](https://developer.apple.com/tutorials/images/com.apple.carplay/list@2x.png)

When you want to convey more information in each row, create rows using the [`CPListImageRowItem`](./cplistimagerowitem.md) type. This type constructs a single row from several smaller elements. Each element contains an image at a minimum, and some include titles, subtitles, or other content. For example, you might use this type of a row to display album artwork for songs in a single playlist. The following illustration shows the different elements you can use to construct rows of this type.

![An illustration that shows the arrangement and content of elements for a row of CPListImageRowItem types. Each row contains multiple elements, and each element has distinct content. The elements in an element row type contain only an image. The elements in the card row type contain an image, title, and subtitle on a colored background. The elements in an image grid row type contain an image, title, and SF Symbol. The elements in a grid row type contain only images in a more compact arrangement. The elements in a condensed row type contain a title, subtitle, image, and SF symbol.](https://developer.apple.com/tutorials/images/com.apple.carplay/different-styles@2x.png)

The [`CPListImageRowItem`](./cplistimagerowitem.md) type requires all elements of the row to be the same type, but different rows in a list interface can contain different elements. For example, you can put card elements in one row and grid elements in an adjacent row. You can also mix [`CPListItem`](./cplistitem.md) and `CPLIstImageRowItem` types in the same section of a list.

## Build the content for your list

When you want to display a list interface from your app, create a [`CPListTemplate`](./cplisttemplate.md) object and fill it with the rows of content you want to display. Create your content in the following order:

1. Create the rows.
2. Create sections for groups of rows.
3. Configure an optional accessory cell configuration.
4. Create the [`CPListTemplate`](./cplisttemplate.md) object.
5. Add a header or other details.

The following example shows the code for creating the contents of the Genres tab in the [Integrating CarPlay with Your Music App](./integrating-carplay-with-your-music-app.md) sample app. This tab contains a list with a static set of genres from which to choose. The list has only one section, and the rows of the section use the [`CPListItem`](./cplistitem.md) type to display the genre names and descriptions. The custom `searchHandlerForItem` method adds code to navigate to the page that contains the songs for each genre.

```
private func genresTemplate() -> CPListTemplate {
    let reggae = CPListItem(text: "Reggae", detailText: "Relax and feel good.")
    reggae.setImage(UIImage(systemName: "sun.max")!)
    searchHandlerForItem(listItem: reggae)
        
    let jazz = CPListItem(text: "Jazz", detailText: "How about some smooth jazz.")
    jazz.setImage(UIImage(systemName: "music.note.house")!)
    searchHandlerForItem(listItem: jazz)
        
    let alternative = CPListItem(text: "Alternative", detailText: "Catch a vibe.")  
    alternative.setImage(UIImage(systemName: "guitars.fill")!)
    searchHandlerForItem(listItem: alternative)

    let hipHop = CPListItem(text: "Hip-Hop", detailText: "Play the latest jams.")
    hipHop.setImage(UIImage(systemName: "music.mic")!)
    searchHandlerForItem(listItem: hipHop)

    let songCharts = CPListItem(text: "Check the Top Song Charts", detailText: "See what's trending.")
    songCharts.setImage(UIImage(systemName: "chart.bar.fill")!)
    // Additional setup...

    let template = CPListTemplate(title: "Genres", 
                               sections: [CPListSection(items: [reggae, jazz, alternative, hipHop, songCharts])])
    template.tabImage = UIImage(systemName: "music.note.list")
    return template
}
```

For lists that contain variable numbers of rows, build your rows programmatically from your app’s data structures. The [Integrating CarPlay with Your Music App](./integrating-carplay-with-your-music-app.md) sample builds a list from an array with someone’s personal playlists, putting each playlist into its own row. The sample uses the [`CPListItem`](./cplistitem.md) type for each row and displays only the name of the playlist.

```
let listItems = playlists.compactMap { (playlist) -> CPListItem? in
    let listItem = CPListItem(text: playlist.name, detailText: "")
    // Additional configuration...

    return listItem
}
```

CarPlay limits the total number of sections and items in a list in order to keep lists manageable in a vehicle. Get the limits from the [`maximumSectionCount`](./cplisttemplate/maximumsectioncount.md) and [`maximumItemCount`](./cplisttemplate/maximumitemcount.md) class properties, and reorganize or prioritize your app’s content to stay within the limits. For example, you might display only someone’s favorites or add hierarchical navigation to minimize the number of items on each page.

## Respond to interactions with list items

When someone selects a row in CarPlay, the system calls your app’s custom code to handle the interaction. Each [`CPListItem`](./cplistitem.md) or [`CPListImageRowItem`](./cplistimagerowitem.md) row has a handler block to respond to interactions anywhere in the row, and you assign your handler to the row’s [`handler`](./cpselectablelistitem/handler.md) property. If your row is a [`CPListImageRowItem`](./cplistimagerowitem.md), you can respond to interactions in specific elements by adding a handler block to the row’s [`listImageRowHandler`](./cplistimagerowitem/listimagerowhandler.md) property instead. CarPlay passes the row as one of your handler’s parameters so you have a reference to it. It also passes a completion block for you to run when you’re handler finishes.

> ❗ **Important**: CarPlay displays a spinning progress indicator while your handler code runs. CarPlay dismisses the indicator only after you run the provided completion block.

The following example shows the handler for a [`CPListImageRowItem`](./cplistimagerowitem.md) that contains [`CPListImageRowItemRowElement`](./cplistimagerowitemrowelement.md) types. The closure determines which element the person selected using the provided index value, and responds to the selection of that element. Before the closure returns, the code calls the block in the `completion` parameter to mark the end of the action.

```
imageRow.listImageRowHandler = { item, index, completion in
    guard let selectedItem = item.elements[index] as? CPListImageRowItemRowElement else {
        Swift.print("Expected a row element but got an unknown type.")
        completion()
        return
    }

    // Create and push new template.
    // ...

    // Call the completion handler before exiting.
    completion()
}
```

If your list displays messages using the [`CPMessageListItem`](./cpmessagelistitem.md) type, you don’t provide handlers for each row. When someone interacts with a message list item, CarPlay determines the type of interaction and forwards the request to one of your app’s SiriKit intents. Implement support for the [`INSendMessageIntent`](../Intents/insendmessageintent.md), [`INSearchForMessagesIntent`](../Intents/insearchformessagesintent.md), and [`INSetMessageAttributeIntent`](../Intents/insetmessageattributeintent.md) intent types to provide the supported responses.

## Add headers and other content to the list

When you configure your [`CPListTemplate`](./cplisttemplate.md) type, you can add a header to draw attention to specific information. Create a [`CPListTemplateDetailsHeader`](./cplisttemplatedetailsheader.md) type and assign it to your list’s [`listHeader`](./cplisttemplate/listheader.md) property to display the information. For example, an audio app might use the header to show details for the selected album.

Individual sections in the list can also have their own headers. When you create a [`CPListSection`](./cplistsection.md) object, specify an optional title and image to display above the rows of the section. You can also add a custom button to perform actions related to the section.

If you’re creating an audio or communication app, you can add an optional row that lets people play media or start calls using Siri. When you create your [`CPListTemplate`](./cplisttemplate.md) type, provide a [`CPAssistantCellConfiguration`](./cpassistantcellconfiguration.md) object with the type of action to perform. CarPlay forwards row-based interactions to your app’s SiriKit handlers. If the row plays media, CarPlay delivers the media item to play to your app’s [`INPlayMediaIntent`](../Intents/inplaymediaintent.md) type. If the row starts a call, CarPlay delivers the call information to your app’s [`INStartCallIntent`](../Intents/instartcallintent.md) type. Use your SiriKit intents to perform the requested action with the provided data.

## See Also

### Lists
- [class CPListTemplate](./cplisttemplate.md)
  A template that displays a single-column list of items in one of several visual styles.
- [class CPListSection](./cplistsection.md)
  A container that groups related items in a list interface.
- [class CPListItem](./cplistitem.md)
  A selectable row in a list interface.
- [class CPListImageRowItem](./cplistimagerowitem.md)
  A row type that displays multiple sub-elements horizontally in a variety of styles.
- [Supporting types for lists](./list-content.md)
  Create sections, single-line items, multi-element rows, headers, and other content for your list.


---

*[View on Apple Developer](https://developer.apple.com/documentation/carplay/creating-a-list-based-interface-for-your-carplay-app)*
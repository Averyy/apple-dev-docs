# Configuring your app’s navigation bar content

**Framework**: CarPlay  
**Role**: Article

Add custom actions to the system-provided navigation bar, and change the behavior of the back button.

## Overview

CarPlay employs a navigation-style interface for all apps, and many CarPlay templates also display a navigation bar with a back button and room for custom buttons. When presenting a template from your app, add custom buttons to the navigation bar if you support actions that apply to your content. For example, you might add a button to navigation bar of [`CPContactTemplate`](./cpcontacttemplate.md) to send a message to the contact.

> **Note**: Navigation bar customizations are available only in templates that adopt the [`CPBarButtonProviding`](./cpbarbuttonproviding.md) protocol. The [`CPListTemplate`](./cplisttemplate.md), [`CPGridTemplate`](./cpgridtemplate.md), [`CPMapTemplate`](./cpmaptemplate.md), [`CPPointOfInterestTemplate`](./cppointofinteresttemplate.md), [`CPInformationTemplate`](./cpinformationtemplate.md), [`CPContactTemplate`](./cpcontacttemplate.md), and [`CPVoiceControlTemplate`](./cpvoicecontroltemplate.md) types adopt the protocol, but others don’t.

## Add custom buttons to your template

To display custom navigation bar buttons when you present a template, add them to the template using the properties of the [`CPBarButtonProviding`](./cpbarbuttonproviding.md) protocol. Create a [`CPBarButton`](./cpbarbutton.md) with the title or image you want to display in the button and add it to your template’s [`leadingNavigationBarButtons`](./cpbarbuttonproviding/leadingnavigationbarbuttons.md) or [`trailingNavigationBarButtons`](./cpbarbuttonproviding/trailingnavigationbarbuttons.md) property. The following example displays a compact template with a navigation bar button to add the contact to an app-specific group.

```swift
func displayContactInterface(contact: CPContact) {
    guard let groupImage = UIImage(systemName: "person.3") else {
        // The “person.3” SF Symbol wasn't found.
        return
    }
    let contactTemplate = CPContactTemplate(contact: contact)
        
    // Add a navigation bar button to add the person to a group.
    let addToGroupButton = CPBarButton(image: groupImage) { button in
        self.addContactToGroup()
    }
    contactTemplate.trailingNavigationBarButtons = [addToGroupButton]
        
    // Present the template.
    self.interfaceController?.pushTemplate(contactTemplate, animated: true, completion: nil)
}
```

Adding buttons to your template is the only step to making them visible. When you present a template with custom buttons, CarPlay automatically animates the transitions to the navigation bars of the incoming and outgoing templates.

## Change the back button behavior

The navigation bar always includes a back button, the default behavior of which pops the current template off the navigation stack.
To change the default behavior, create your own [`CPBarButton`](./cpbarbutton.md) object and configure it with the action you want. Assign your custom button to your template’s [`backButton`](./cpbarbuttonproviding/backbutton.md) property to install it. CarPlay performs the action from your button instead of the default action, but the button retains the default system appearance instead of adopting your button’s appearance.

## See Also

### Navigation bar
- [protocol CPBarButtonProviding](./cpbarbuttonproviding.md)
  The interface templates you use to manage buttons in the navigation bar.
- [class CPBarButton](./cpbarbutton.md)
  A button that appears in a navigation bar.
- [class CPMessageComposeBarButton](./cpmessagecomposebarbutton.md)
  A button that activates Siri and initiates the process for composing a message.


---

*[View on Apple Developer](https://developer.apple.com/documentation/carplay/configuring-your-apps-navigation-bar-content)*
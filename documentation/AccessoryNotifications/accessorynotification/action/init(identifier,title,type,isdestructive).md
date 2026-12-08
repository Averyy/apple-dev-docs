# init(identifier:title:type:isDestructive:)

**Framework**: Accessory Notifications  
**Kind**: init  
**Role**: Initializer

Initializes a notification action with an identifier, title, type, and destructive state.

**Availability**:
- iOS 27.3+

## Declaration

```swift
init(identifier: String, title: String? = nil, type: AccessoryNotification.Action.ActionType, isDestructive: Bool)
```

## Parameters

- `identifier`: A unique identifier for the action.
- `title`: The action’s display title.
- `type`: The action’s type.
- `isDestructive`: A Boolean value that indicates whether the action performs a destructive task.

## See Also

### Creating an action
- [init(identifier: String, title: String?, type: AccessoryNotification.Action.ActionType)](./init%28identifier,title,type%29.md)
  Initializes a notification action with the given identifier, title, and type.


---

*[View on Apple Developer](https://developer.apple.com/documentation/accessorynotifications/accessorynotification/action/init(identifier:title:type:isdestructive:))*
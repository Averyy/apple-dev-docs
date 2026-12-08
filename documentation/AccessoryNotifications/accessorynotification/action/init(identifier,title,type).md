# init(identifier:title:type:)

**Framework**: Accessory Notifications  
**Kind**: init  
**Role**: Initializer

Initializes a notification action with the given identifier, title, and type.

**Availability**:
- iOS 26.5+

## Declaration

```swift
init(identifier: String, title: String? = nil, type: AccessoryNotification.Action.ActionType)
```

## Parameters

- `identifier`: A unique identifier for the action.
- `title`: The action’s display title.
- `type`: The action’s type.

## See Also

### Creating an action
- [init(identifier: String, title: String?, type: AccessoryNotification.Action.ActionType, isDestructive: Bool)](./init%28identifier,title,type,isdestructive%29.md)
  Initializes a notification action with an identifier, title, type, and destructive state.


---

*[View on Apple Developer](https://developer.apple.com/documentation/accessorynotifications/accessorynotification/action/init(identifier:title:type:))*
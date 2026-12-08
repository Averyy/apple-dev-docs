# NSSharingService

**Framework**: AppKit  
**Kind**: class  
**Role**: Class

An object that shares content with system services, apps like Mail or Safari, or custom services that you define.

**Availability**:
- macOS 10.8+

## Declaration

```swift
class NSSharingService
```

```objc
@interface NSSharingService : NSObject
```

## Overview

`NSSharingService` shares content with system services, apps like Mail or Safari, or custom services you define. It gives you a consistent way to share [`NSURL`](../Foundation/nsurl.md), [`NSString`](../Foundation/nsstring.md), [`NSImage`](./nsimage.md), or [`NSItemProvider`](../Foundation/nsitemprovider.md) instances, or anything that implements [`NSPasteboardWriting`](./nspasteboardwriting.md). A file URL shares the file’s contents, and a remote URL shares the URL itself.

The service hands your content to the system or to the app that provides the service. For example, you can open a new message in Mail, show the AirDrop recipient window, send an iMessage, add a page to the Safari Reading List, or start a CloudKit sharing session.

You can use `NSSharingService` directly in your app. The example below shares text and an optional photo in a new iMessage. The view controller adopts [`NSSharingServiceDelegate`](./nssharingservicedelegate.md) so you can receive the outcome. You create an [`NSItemProvider`](../Foundation/nsitemprovider.md) from the photo’s file URL, set the recipients, and pass the items to [`perform(withItems:)`](./nssharingservice/perform%28withitems%29.md):

**Swift**:

```swift
@IBAction func shareByMessage(_ sender: NSButton) {
    guard let service = NSSharingService(named: .composeMessage) else { return }
    service.delegate = self
    service.recipients = ["friend@example.com"]

    var items: [Any] = [textView.string]
    if let photoURL, let provider = NSItemProvider(contentsOf: photoURL) {
        items.append(provider)
    }
    service.perform(withItems: items)
}
```

**Objective-C**:

```objc
- (IBAction)shareByMessage:(id)sender {
    NSSharingService *service = [NSSharingService sharingServiceNamed:NSSharingServiceNameComposeMessage];
    service.delegate = self;
    service.recipients = @[@"friend@example.com"];

    NSMutableArray *items = [NSMutableArray arrayWithObject:self.textView.string];
    NSItemProvider *photoProvider = self.photoURL ? [[NSItemProvider alloc] initWithContentsOfURL:self.photoURL] : nil;
    if (photoProvider) {
        [items addObject:photoProvider];
    }
    [service performWithItems:items];
}
```

Each service accepts only certain kinds of items, so a service that’s available for one set of items might not be available for another. Call [`canPerform(withItems:)`](./nssharingservice/canperform%28withitems%29.md) with the items you intend to share to determine whether the service is eligible, and enable your share control only if it returns `true`. Call the method again whenever the items change, such as when someone edits the text or chooses a different image.

## Add a custom sharing service

In addition to the services the system provides, create your own with [`init(title:image:alternateImage:handler:)`](./nssharingservice/init%28title,image,alternateimage,handler%29.md). The handler runs when people choose the service. It receives no parameters, so use your app’s state to find the content to share.

Use a custom service the same way as a system service. The following example creates a service that uploads an image and performs it from a button:

**Swift**:

```swift
let icon = NSImage(systemSymbolName: "arrow.up.circle", accessibilityDescription: nil)!
lazy var uploadService = NSSharingService(title: "Upload Photo",
                                          image: icon,
                                          alternateImage: nil) { [weak self] in
    guard let image = self?.image else { return }
    self?.upload(image)
}

@IBAction func uploadPhoto(_ sender: NSButton) {
    guard let photoURL, let provider = NSItemProvider(contentsOf: photoURL) else { return }
    uploadService.perform(withItems: [provider])
}
```

**Objective-C**:

```objc
- (NSSharingService *)uploadService {
    if (!_uploadService) {
        __weak typeof(self) weakSelf = self;
        NSImage *icon = [NSImage imageWithSystemSymbolName:@"arrow.up.circle" accessibilityDescription:nil];
        _uploadService = [[NSSharingService alloc] initWithTitle:@"Upload Photo" image:icon alternateImage:nil handler:^{
            [weakSelf upload:weakSelf.image];
        }];
    }
    return _uploadService;
}

- (IBAction)uploadPhoto:(id)sender {
    NSItemProvider *provider = self.photoURL ? [[NSItemProvider alloc] initWithContentsOfURL:self.photoURL] : nil;
    if (!provider) { return; }
    [self.uploadService performWithItems:@[provider]];
}
```

To offer a custom service alongside the system services, add it to an [`NSSharingServicePicker`](./nssharingservicepicker.md). Use a picker when people choose from several services, and perform a service directly when your interface has a dedicated control for it. To add your service to the picker, implement [`sharingServicePicker(_:sharingServicesForItems:proposedSharingServices:)`](./nssharingservicepickerdelegate/sharingservicepicker%28_,sharingservicesforitems,proposedsharingservices%29.md) in the picker’s delegate, and return the proposed services along with your own:

**Swift**:

```swift
func sharingServicePicker(_ sharingServicePicker: NSSharingServicePicker,
                          sharingServicesForItems items: [Any],
                          proposedSharingServices proposedServices: [NSSharingService]) -> [NSSharingService] {
    return proposedServices + [uploadService]
}
```

**Objective-C**:

```objc
- (NSArray<NSSharingService *> *)sharingServicePicker:(NSSharingServicePicker *)sharingServicePicker
                              sharingServicesForItems:(NSArray *)items
                              proposedSharingServices:(NSArray<NSSharingService *> *)proposedServices {
    return [proposedServices arrayByAddingObject:self.uploadService];
}
```

Create the picker with the items to share, assign your delegate to its [`delegate`](./nssharingservicepicker/delegate.md) property, and show it with [`show(relativeTo:of:preferredEdge:)`](./nssharingservicepicker/show%28relativeto,of,preferrededge%29.md).

## Topics

### Creating a Sharing Service
- [init?(named: NSSharingService.Name)](./nssharingservice/init%28named%29.md)
  Returns a sharing service instance representing the specified service name.
- [init(title: String, image: NSImage, alternateImage: NSImage?, handler: () -> Void)](./nssharingservice/init%28title,image,alternateimage,handler%29.md)
  Creates a custom sharing service object.
- [NSSharingService.Name](./nssharingservice/name.md)
  Constants that describe the sharing services that macOS supports.
### Managing the Delegate
- [var delegate: (any NSSharingServiceDelegate)?](./nssharingservice/delegate.md)
  Specifies the delegate of the sharing service.
- [protocol NSSharingServiceDelegate](./nssharingservicedelegate.md)
  A set of methods that you use to customize the position and animation of a share sheet, and to be notified whether the item is successfully shared.
### Querying Service Availability
- [func canPerform(withItems: [Any]?) -> Bool](./nssharingservice/canperform%28withitems%29.md)
  Returns whether the service can share all the specified items.
### Getting the Service’s Details
- [var accountName: String?](./nssharingservice/accountname.md)
  The account name used for posting on Twitter or Sina Weibo.
- [var alternateImage: NSImage?](./nssharingservice/alternateimage.md)
  The alternate image representing the sharing service.
- [var image: NSImage](./nssharingservice/image.md)
  The primary image representing the sharing service.
- [var title: String](./nssharingservice/title.md)
  The title of the sharing service.
### Configuring the Service
- [var menuItemTitle: String](./nssharingservice/menuitemtitle.md)
  The title of the service in the Share menu.
- [var recipients: [String]?](./nssharingservice/recipients.md)
  An array containing the user handles of the desired recipients.
- [var subject: String?](./nssharingservice/subject.md)
  The subject of the post.
### Sharing Items
- [func perform(withItems: [Any])](./nssharingservice/perform%28withitems%29.md)
  Manually performs the service on the provided items.
### Providing CloudKit Share Options
- [NSSharingService.CloudKitOptions](./nssharingservice/cloudkitoptions.md)
  Constants that describe how a participant can configure a CloudKit share.
### Getting the Shared Items
- [var attachmentFileURLs: [URL]?](./nssharingservice/attachmentfileurls.md)
  An array of NSURL objects representing the files that were shared.
- [var messageBody: String?](./nssharingservice/messagebody.md)
  The message body as a string.
- [var permanentLink: URL?](./nssharingservice/permanentlink.md)
  A permanent URL (permalink) that your app can use to access the post.
### Deprecated
- [class func sharingServices(forItems: [Any]) -> [NSSharingService]](./nssharingservice/sharingservices%28foritems%29.md)
  Returns a list of sharing services which could share all the provided items together.

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)

## See Also

### App Services
- [class NSSharingServicePicker](./nssharingservicepicker.md)
  A list of sharing services that the user can choose from.
- [protocol NSPreviewRepresentableActivityItem](./nspreviewrepresentableactivityitem.md)
  An interface you adopt in custom objects that you want to share using the macOS share sheet.
- [class NSSharingServicePickerToolbarItem](./nssharingservicepickertoolbaritem.md)
  A toolbar item that displays the macOS share sheet.
- [protocol NSServicesMenuRequestor](./nsservicesmenurequestor.md)
  A set of methods that support interaction with items users can share through a sharing service.
- [protocol NSCloudSharingServiceDelegate](./nscloudsharingservicedelegate.md)
  A set of methods for responding to the life cycle events of the cloud-sharing service.
- [Services Functions](./services-functions.md)
  Configure the contents of your app’s Services menu.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appkit/nssharingservice)*
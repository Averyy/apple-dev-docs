# Building and testing a Safari web extension

**Framework**: Safari Services  
**Role**: Sample Code  
**Download**: [BuildingAndTestingASafariWebExtension.zip](https://docs-assets.developer.apple.com/published/d74fe4c56ae7/BuildingAndTestingASafariWebExtension.zip)

Block distracting sites in Safari by building a web extension from HTML, CSS, and JavaScript, then connect it to a native app.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+
- Xcode 27.0+

## Overview

The Shiny OnTrack sample is a Safari web extension that helps people stay focused by blocking distracting websites. You build it from the ground up using standard WebExtension APIs, so the same code runs in Safari on iOS, iPadOS, macOS, and visionOS. Because a web extension is made of HTML, CSS, and JavaScript, you can develop it in any code editor and load it into Safari without an Xcode project.

The extension lets people:

- Add and remove sites on a block list from an options page.
- Choose a Light mode that allows up to 10 minutes of browsing on a blocked site, with a countdown timer injected onto the page.
- Choose a Full mode that redirects navigations to blocked sites to a custom page.
- Persist the block list and mode across Safari restarts.

The sample also pairs the extension with a containing app. When someone changes the block list, the extension asks the app to require biometric authentication first, which shows how a web extension can reach native system features through its app.

> **Note**: This sample code project is associated with WWDC26 session 216: [Create web extensions for Safari](https://developer.apple.com/videos/play/wwdc2026/216).

## Configure the sample code project without Xcode

1. In Safari, choose Safari > Settings.
2. Click the Advanced tab and select the “Show features for web developers” checkbox.
3. Click the Developer tab.
4. Click the Add Temporary Extension button.
5. Browse to the sample code project’s `Resources` folder and click Select.

## Configure the sample code project with Xcode

1. Perform steps 1 through 3 from “Configure the sample code project without Xcode” above.
2. Select the “Allow unsigned extensions” checkbox.
3. In Xcode, select the Shiny OnTrack target.
4. Click the Signing & Capabilities tab.
5. For the Signing Certificate option, choose Sign to Run Locally. (Leave Team set to None.)
6. Select the Shiny OnTrack Extension target, and repeat steps 4 and 5.

## Declare the extension in a manifest

Every web extension begins with a manifest, a JSON file that tells Safari what the extension is and what it can do. The sample’s `manifest.json` names the extension, sets its icon and options page, and lists the permissions the extension needs to block content, store data, and inject scripts, as the following manifest shows:

```json
{
  "manifest_version": 3,
  "name": "Shiny OnTrack",
  "description": "Stay on track while you browse the web",
  "version": "1.0",

  "icons": {
    "512": "images/icon.svg"
  },

  "options_ui": {
    "page": "options.html"
  },

  "permissions": [
    "declarativeNetRequestWithHostAccess",
    "storage",
    "scripting"
  ],

  "optional_host_permissions": [ "*://*/*" ],

  "background": {
    "scripts": [ "background.js" ],
    "type": "module"
  },

  "web_accessible_resources": [
    {
      "resources": ["blocked.html"],
      "matches": [ "*://*/*" ]
    }
  ]
}
```

The manifest requests host access through `optional_host_permissions` rather than `host_permissions`, so the extension starts with no access to any site. It requests access to a specific domain only when someone adds that domain to the block list. This keeps the extension aligned with Safari’s privacy model, which puts people in control of which sites an extension can read.

## Block sites with declarative rules

The sample blocks navigations to distracting sites with the `declarativeNetRequest` API. In `rules.js`, the extension builds a redirect rule for a host: when a request to that host matches, Safari sends the navigation to a custom page bundled in the extension instead of loading the site, as the following code shows:

```javascript
function createRedirectRule(host) {
  return {
    id: hostToRuleID(host),
    priority: 1,
    action: {
      type: "redirect",
      redirect: { extensionPath: "/blocked.html" }
    },
    condition: {
      urlFilter: `||${host}`,
      resourceTypes: ["main_frame"]
    }
  }
}
```

Because each rule needs a unique integer ID, the sample derives one from the host string with a small hashing helper, `hostToRuleID`. The extension adds and removes these dynamic rules at runtime through `browser.declarativeNetRequest.updateDynamicRules`, since it can’t know which sites a person wants to block ahead of time, as the following code shows:

```javascript
export async function createRules(hosts) {
  try {
    await browser.declarativeNetRequest.updateDynamicRules({
      addRules: hosts.map(createRedirectRule)
    })
  } catch {
    console.log("Failed to create declarative net request rules")
  }
}
```

Redirecting a request requires access to the target page, so the manifest uses the `declarativeNetRequestWithHostAccess` permission. Blocking alone wouldn’t need page access, but the sample redirects to its own page, which does.

## Request access to a site at runtime

When someone adds a host to the block list, the sample requests access to that domain and its subdomains before it does anything else. The `addHost` function in `host.js` calls `browser.permissions.request`, and stops if the person declines, as the following code shows:

```javascript
export async function addHost(host, blockingMode) {
  if (!host)
    return

  const granted = await browser.permissions.request({
    origins: [`*://${host}/*`, `*://*.${host}/*`]
  })
  if (!granted)
    return

  if (blockingMode === "full")
    await createRules([host])

  await registerScripts([host])

  let existingHosts = await getHosts()
  let updatedHosts = [...existingHosts, host]
  await updateHosts(updatedHosts)
}
```

The manifest declares `optional_host_permissions` so the extension can request access at the moment it’s needed rather than upfront. After access is granted, the function creates a redirect rule when the extension is in Full mode and registers a content script for the timer in either mode, then records the host in storage.

## Inject a timer with content scripts

Light mode injects a timer onto blocked pages so people can browse for a limited time. The sample registers content scripts dynamically with the `scripting` API, since it learns which sites to target only when someone adds them. The `contentScript` helper in `scripting.js` describes the script to inject, including an ID and a persistence flag, as the following code shows:

```javascript
function contentScript(host) {
  return {
    id: `cs-${host}`,
    js: ["content.js"],
    css: ["content.css"],
    matches: [`*://${host}/*`, `*://*.${host}/*`],
    persistAcrossSessions: true
  };
}

export async function registerScripts(hosts) {
  const scripts = hosts.map(contentScript);
  try {
    await browser.scripting.registerContentScripts(scripts);
  } catch {
    console.log("Failed to register content scripts");
  }
}
```

Setting `persistAcrossSessions` to `true` keeps the registered scripts in place after Safari relaunches. The injected `content.js` builds a card on the page and counts down from ten minutes, then sends the person to the extension’s blocked page when time runs out, as the following code shows:

```javascript
const interval = setInterval(() => {
  seconds--

  const minutesDisplay = Math.floor(seconds / 60).toString().padStart(2, '0')
  const secondsDisplay = (seconds % 60).toString().padStart(2, '0')
  display.textContent = `${minutesDisplay}:${secondsDisplay}`

  if (seconds <= 0) {
    clearInterval(interval)
    navigateToPage("blocked.html")
  }
}, 1000)
```

## Persist the block list

To keep the block list available the next time Safari reloads, the sample writes it to local storage rather than holding it in memory. The helpers in `storage.js` read and write the list of hosts and the current block mode through `browser.storage.local`, as the following code shows:

```javascript
export async function getHosts() {
  const { hosts = [] } = await browser.storage.local.get("hosts")
  return hosts
}

export async function updateHosts(hosts) {
  await browser.storage.local.set({ hosts: hosts })
}
```

The sample uses local storage, which writes to disk, so the block list is still available after the person quits and reopens Safari. The options page reads the stored hosts on load to render the list, and `addHost` and `removeHost` keep the stored copy in sync as people edit it.

## Re-register scripts after an update

Registered content scripts persist across Safari restarts but not across extension updates, so an update would otherwise drop the timers. The background page in `background.js` listens for the `onInstalled` event and, when the reason is an update, reads the saved hosts and registers their content scripts again, as the following code shows:

```javascript
browser.runtime.onInstalled.addListener(async (details) => {
  if (details.reason !== "update")
    return;

  const { hosts = [] } = await getHosts()
  await registerScripts(hosts)
})
```

The sample uses a background page rather than a service worker because a background page has access to the DOM.

## Reach native features with messaging

The sample protects the block list by asking its containing app to require biometric authentication before a change. The background page sends a message to the app with `browser.runtime.sendNativeMessage` and returns whether authentication succeeded, as the following code shows:

```javascript
export async function requestBioAuth() {
  const message = { "message": "requestBioAuth" }
  const response = await browser.runtime.sendNativeMessage(message)
  return response?.success
}
```

On the native side, `SafariWebExtensionHandler` receives the message. The handler reads the message payload with the [`SFExtensionMessageKey`](./sfextensionmessagekey.md) key, checks for the `requestBioAuth` request, and evaluates a Local Authentication policy for biometrics, as the following code shows:

```swift
func beginRequest(with context: NSExtensionContext) {
  let request = context.inputItems.first as? NSExtensionItem

  let message = request?.userInfo?[SFExtensionMessageKey] as? [String: Any]

  os_log(.default, "Received message from browser.runtime.sendNativeMessage: %@", String(describing: message))

  if message?["message"] as? String == "requestBioAuth" {
    let lAContext = LAContext()
    Task {
      do {
        let success = try await lAContext.evaluatePolicy(
          .deviceOwnerAuthenticationWithBiometrics,
          localizedReason: "Authenticate to change blocked sites"
        )
        self.reply(context: context, success: success)
      } catch {
        self.reply(context: context, success: false)
      }
    }
  }
}
```

The handler sends its result back to the extension by setting the same [`SFExtensionMessageKey`](./sfextensionmessagekey.md) on an `NSExtensionItem` and completing the request. This round trip lets the web extension use a system capability, biometric authentication, that the web platform doesn’t provide on its own. The following code shows the reply:

```swift
private func reply(context: NSExtensionContext, success: Bool) {
  let response = NSExtensionItem()
  response.userInfo = [SFExtensionMessageKey: ["success": success]]
  context.completeRequest(returningItems: [response], completionHandler: nil)
}
```

## See Also

### New extensions
- [Creating a Safari web extension](./creating-a-safari-web-extension.md)
  Build a Safari web extension in Xcode.
- [Modernizing Safari Web Extensions](./modernizing-safari-web-extensions.md)
  Learn about enhancements to Safari Web Extensions.
- [Developing a Safari Web Extension](./developing-a-safari-web-extension.md)
  Customize and enhance web pages by building a Safari web extension.


---

*[View on Apple Developer](https://developer.apple.com/documentation/safariservices/building-and-testing-a-safari-web-extension)*
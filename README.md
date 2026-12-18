# KamiruCho Tapo

An optional family driver for [KamiruCho](https://github.com/effishen/KamiruCho). It checks streams on assigned Tapo C-series cameras and adds local device settings when the camera accepts a secure connection. Core can show live video, manage local presets and rotate a picture without this driver.

## Setup

1. In Core 0.1.0-dev.32 or later, open **Settings → Drivers → Add** to install the Tapo driver. If the package is available locally, use **Discover**.
2. In **Assignments**, select the cameras for Tapo. In **Installed**, select **Tapo** and choose **Enable**.
3. Select **Manage** next to the camera you want to check. **Check streams** briefly subscribes to its profiles. Inspect the actual video codec, detected PCMA audio and approximate bitrate. The daily and weekly estimates use the measured main stream rate. Scene changes, audio and container overhead affect actual storage. The check writes no video.

## Check camera firmware

In **Settings → Drivers → Tapo**, select **Check firmware** beside an assigned camera or **Check all firmware** to review the supported cameras in sequence. The same check is available under **Manage camera → Tapo driver**. The catalogue covers C210, C225, C260 and TC70. On TC70, the local settings check is restricted to reading privacy status for Wi-Fi management.

The camera needs a working local ONVIF account. It can stay blocked from the internet. KamiruCho checks its identity, reads the running build and hardware revision, and looks up TP-Link’s public release notes over HTTPS. This works without a Tapo settings login, a cloud account, certificate approval for the local settings service or permission to edit the camera.

Expand the result to see the date, installed build, published build, regional variant and the manufacturer's page. A match applies to the published list. The camera may omit its region, and [TP-Link rolls releases out in stages](https://www.tp-link.com/sg/support/faq/2688/). An unknown hardware revision stops the website lookup. Unrecognised pages, mismatched regions and incomplete versions cannot establish an update. If the device has changed version, choose **Refresh capabilities** in **Manage camera** to refresh its registration.

KamiruCho saves the last comparison locally. Opening this page does not start another check. Removing the assignment clears the saved result.

### Firmware files

Many pages list releases without offering files. **Download firmware ZIP** appears only for a newer release with a confirmed camera region and an explicit matching ZIP on TP-Link’s official firmware host. Downloads require confirmation and expire after an hour. The browser checks that the transfer matches Core’s SHA-256 digest. That digest cannot verify the manufacturer’s signature.

KamiruCho never flashes the camera or opens its internet access. See [TP-Link’s update instructions](https://www.tp-link.com/sg/support/faq/2621/) for the manufacturer's installation route.

## Local settings

1. On a trusted network, choose **Check certificate**. Verify the device and fingerprint before choosing **Trust certificate**.
2. Choose **Check compatibility**. This asks the device which settings protocol it offers, without sending a Tapo user name or sign-in proof. Some cameras count the check toward their sign-in limit. Wait at least 15 minutes between checks.
3. Select **Read camera settings** if offered. Core verifies the registered identity, firmware and pinned certificate before trying the saved local Camera Account. A refused sign-in pauses further attempts for 15 minutes. After a firmware change, open **Manage camera** and use **Refresh capabilities** before checking compatibility again.

TPAP, an unknown response or a local account restriction can prevent settings access. Use **Manage camera → Check local connection** for standard streaming and position feedback. These functions work independently of the driver. No cloud login is available.

The driver shows only settings reported in a recognised form. Editing requires the camera to report that privacy mode is off. Turn on **Allow confirmed camera setting changes**, choose **Save settings** and read the camera again. Select a new value for the status light, infrared mode or tracking. Choose **Apply to camera** to confirm. KamiruCho saves your choice, applies it on the camera and reads it back. The device can keep a change after you disable the driver.

## Switch Wi-Fi on a single camera

The experimental Tapo route is available from **Manage camera → Switch Wi-Fi** when standard ONVIF Wi-Fi management is unavailable. Enable **Allow individually confirmed Wi-Fi switches** in the Tapo driver and save. This permission starts off. The separate permission for picture settings can stay off.

1. Verify the camera certificate, check compatibility and read the local settings as described above. A streaming login may lack these permissions. The camera must report that privacy mode is off.
2. Return to **Switch Wi-Fi** and select **Scan using Tapo**. Confirm a scan. Only the camera looks for networks. Choose a compatible personal network and enter its Wi-Fi passphrase locally.
3. Select **Review change**. Confirm the camera and both network names. The selected camera may lose its live view and recording connection. Keep the previous network available and be prepared to reach the camera physically.
4. After the switch, choose **Verify connection**. A lost reply leaves the result unknown. If the address changed, reconnect the existing camera using its new address and check its identity and preview.

Support depends on the firmware. [TP-Link’s app support](https://www.tp-link.com/sg/support/faq/5247/) and local commands can differ. A camera may list nearby networks but refuse to join after initial setup. KamiruCho never resets a camera or automatically repeats a switch.

Core sends the credentials directly to the pinned device using the encrypted local session. The camera protocol also uses a conventional RSA wrapper. The worker sees the operation and privacy state only. Core stores the verified network name and time in the encrypted camera record, never the passphrase. Reconnecting a camera cannot trigger a network change.

## Restoring a camera

Under **Manage camera → Applied on the camera**, compare each saved preference with the last reported device value. Reading settings does not replace your preferences. When you add the same camera again, KamiruCho recognises its device identity and attempts to restore eligible settings. A new login, driver assignment or certificate may need your approval first. Complete those checks and choose **Restore now**. **Stop restoring** removes a saved preference and leaves the camera as it is.

Tracking may move the physical camera. If a read reports tracking or privacy mode, Core pauses manual movement while this driver is active. Read settings again after making changes elsewhere. Privacy status is read-only. A network interruption during a change can leave the result uncertain. Confirm the picture and read the camera again.

Removing the camera assignment or the driver clears certificate trust. A changed certificate requires separate device verification. Use **Forget certificate** only after checking the device. Firmware installation, two-way talk, cloud login and vendor presets are outside this driver.

## Boundaries

Core handles the local connection and credentials. The isolated worker interprets model, firmware, stream counters and approved setting values. It receives no credentials, media, camera address or unrestricted network access. The optional device settings link requires TLS 1.2 or newer and a compatible type 3 SHA-256 challenge. Legacy logins are unavailable.

The `tapo.releases` permission lets an administrator request a comparison. Core constructs a public URL using a supported model and a short numeric hardware revision. It sends no camera address, account information, device identifier, installed firmware string or image to TP-Link. Identical public pages can be reused for one minute. The worker cannot open network sockets or choose the destination.

## Build

Use Python 3.11 or later from a clean checkout. The output file must be new.

```sh
python3 -IB package.py KamiruCho-Driver-Tapo.kcp
```

The builder reports the file SHA-256 for comparison with the release asset. Only install packages from sources you trust. A checksum detects corruption and cannot identify the publisher. See [Extension API 1](https://github.com/effishen/KamiruCho/blob/main/EXTENSIONS.md).

GNU GPL version 3. See [LICENSE](LICENSE).

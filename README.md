# KamiruCho Tapo

An optional family driver for [KamiruCho](https://github.com/effishen/KamiruCho). It checks streams on assigned Tapo C-series cameras and adds local device settings when the camera accepts a secure connection. Core can show live video, manage local presets and rotate a picture without this driver.

## Setup

1. In Core 0.1.0-dev.22 or later, open **Settings → Drivers → Add** to install the signed Tapo driver. If the package is available locally, use **Discover**.
2. In **Assignments**, select the cameras for Tapo. In **Installed**, select **Tapo** and choose **Enable**.
3. Select **Manage** next to the camera you want to check. **Check streams** briefly subscribes to its profiles. Inspect the actual video codec, detected PCMA audio and approximate bitrate. The daily and weekly estimates use the measured main stream rate. Scene changes, audio and container overhead affect actual storage. The check writes no video.

## Local settings

1. On a trusted network, choose **Check certificate**. Verify the device and fingerprint before choosing **Trust certificate**.
2. Choose **Check compatibility**. This asks the device which settings protocol it offers, without sending a Tapo user name or sign-in proof. Some cameras count the check toward their sign-in limit. Wait at least 15 minutes between checks.
3. Select **Read camera settings** if offered. Core verifies the registered identity, firmware and pinned certificate before trying the saved local Camera Account. A refused sign-in pauses further attempts for 15 minutes. After a firmware change, open **Manage camera** and use **Refresh capabilities** before checking compatibility again.

TPAP, an unknown response or a local account restriction can prevent settings access. Use **Manage camera → Check local connection** for standard streaming and position feedback. These functions work independently of the driver. No cloud login is available.

The driver shows only settings reported in a recognised form. Editing requires the camera to report that privacy mode is off. Turn on **Allow confirmed camera setting changes**, choose **Save settings** and read the camera again. Select a new value for the status light, infrared mode or tracking. Choose **Apply to camera** to confirm. KamiruCho saves your choice, applies it on the camera and reads it back. The device can keep a change after you disable the driver.

## Restoring a camera

Under **Manage camera → Applied on the camera**, compare each saved preference with the last reported device value. Reading settings does not replace your preferences. When you add the same camera again, KamiruCho recognises its device identity and attempts to restore eligible settings. A new login, driver assignment or certificate may need your approval first. Complete those checks and choose **Restore now**. **Stop restoring** removes a saved preference and leaves the camera as it is.

Tracking may move the physical camera. If a read reports tracking or privacy mode, Core pauses manual movement while this driver is active. Read settings again after making changes elsewhere. Privacy status is read-only. A network interruption during a change can leave the result uncertain. Confirm the picture and read the camera again.

Removing the camera assignment or the driver clears certificate trust. A changed certificate requires separate device verification. Use **Forget certificate** only after checking the device. Camera firmware updates, two-way talk, cloud login and vendor presets are outside this driver.

## Boundaries

Core handles the local connection and credentials. The isolated worker interprets model, firmware, stream counters and approved setting values. It receives no credentials, media, camera address or unrestricted network access. The camera link requires TLS 1.2 or newer and a compatible type 3 SHA-256 challenge. Legacy logins are unavailable.

GNU GPL version 3. See [LICENSE](LICENSE).

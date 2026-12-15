# KamiruCho Tapo

An optional family driver for [KamiruCho](https://github.com/effishen/KamiruCho). It checks streams on assigned Tapo C-series cameras and adds local device settings when the camera accepts a secure connection. Core can show live video, manage local presets and rotate a picture without this driver.

## Setup

1. Use Core 0.1.0-dev.17 or later with extension API 1. Install the signed driver package from this repository in **Plugins → Add**.
2. In **Assignments**, select the cameras for Tapo. In **Installed**, select **Tapo** and choose **Enable**.
3. Choose a camera. **Check streams** briefly subscribes to its profiles. Inspect the actual video codec, detected PCMA audio and approximate bitrate. The daily storage estimate uses a short sample of the main stream. Scene changes, audio, container overhead and interruptions affect actual storage. The check writes no video.

## Local settings

Use **Check certificate** on a trusted network. Verify the camera and certificate fingerprint before choosing **Trust certificate**. Select **Read camera settings**. Core checks the registered device identity and the approved certificate. It uses only the stored local Camera Account. Some firmware accepts this account for RTSP and ONVIF but refuses the additional settings protocol. A failed account check pauses further attempts for 15 minutes. No cloud login is available.

The driver shows only settings reported in a recognised form. To edit, turn on **Allow confirmed camera setting changes**, choose **Save settings** and read the camera again. Select a new value for the status light, infrared mode or tracking. Choose **Apply to camera** to confirm. Core reads back the value. The device can keep a change after you disable the driver.

Tracking may move the physical camera. If a read reports tracking or privacy mode, Core pauses manual movement while this driver is active. Read settings again after making changes elsewhere. Privacy status is read-only. A network interruption during a change can leave the result uncertain. Confirm the picture and read the camera again.

Removing the camera assignment or the driver clears certificate trust. A changed certificate requires separate device verification. Use **Forget certificate** only after checking the device. Camera firmware updates, two-way talk, cloud login and vendor presets are outside this driver.

## Boundaries

Core handles the local connection and credentials. The isolated worker interprets model, firmware, stream counters and approved setting values. It receives no credentials, media, camera address or unrestricted network access. The camera link requires TLS 1.2 or newer and a compatible type 3 SHA-256 challenge. Legacy logins are unavailable.

GNU GPL version 3. See [LICENSE](LICENSE).

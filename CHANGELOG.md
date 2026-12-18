# Changelog

## 0.1.0-dev.5 · Development preview

- With Core 0.1.0-dev.32, try **Manage camera → Switch Wi-Fi** on a compatible camera. The separate **Allow individually confirmed Wi-Fi switches** option starts off.
- The local Tapo route is experimental. It requires a trusted certificate, verified local settings login, privacy off and a camera scan. Some firmware refuses network changes after setup. TC70 can check privacy for this workflow.
- Core keeps network names, passphrases and camera credentials out of the driver. Enabling Wi-Fi leaves general camera edits unchanged.

## 0.1.0-dev.4 · Development preview

- Build a reproducible .kcp file with Python alone. Core checks the SHA-256 checksum and asks you to review the source and permissions. No publisher keys are required.
- Update to Core 0.1.0-dev.30 or later before installing this package. Worker permissions are unchanged.

## 0.1.0-dev.3 · Development preview

- Update Core to 0.1.0-dev.29 first. This driver adds the `tapo.releases` permission for administrator-requested firmware checks.
- Compare assigned C210, C225, C260 and TC70 cameras with TP-Link’s published builds. Check one camera or all supported cameras. TC70 support covers firmware checks only.
- See the last local comparison, region information, publication date and source. The camera needs only a local connection.
- Offer a confirmed browser download when a newer release explicitly links an eligible TP-Link ZIP for the exact hardware and region. Many listings contain release notes only. Camera firmware installation remains unavailable.

## 0.1.0-dev.2 · Development preview

- Estimate a week of continuous recording from the measured main stream. Skip stale samples and unknown bitrates.
- Require a positive privacy-off reading before offering physical changes.
- Use Core 0.1.0-dev.19 or later for the local settings compatibility check, sign-in status and weekly estimate.

## 0.1.0-dev.1 · Development preview

- Check the active video and audio profiles of assigned Tapo cameras and estimate daily storage.
- Read compatible local settings through the Core certificate and account broker. Confirm changes and check the resulting value.
- Require KamiruCho Core 0.1.0-dev.17 or later. Physical edits start disabled.

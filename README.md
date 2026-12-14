# vpm.etworks.xyz

One [VRChat Creator Companion](https://vcc.docs.vrchat.com/) listing for every VRChat package by Maddie/Matta (E_DX).

**Add it to VCC:** open [vpm.etworks.xyz](https://vpm.etworks.xyz/) and click **Add to VCC**, or paste
`https://vpm.etworks.xyz/vpm.json` into **Settings → Packages → Add Repository**.

| Package | From |
|---|---|
| VideoRBI (`com.edx-x11.videorbi`) | [VideoRBI](https://github.com/Edx-X11/VideoRBI) |
| CommonRBI (`com.edx-x11.commonrbi`) | [VideoRBI](https://github.com/Edx-X11/VideoRBI) |
| E_DX Weather Board (`com.edx-x11.weatherboard`) | [EDX Live Weather](https://github.com/Edx-X11/E_DX-s-weather-script) |
| E_DX Udon Core (`com.edx-x11.udoncore`) | [RBI Seedgen](https://github.com/Edx-X11/seedgen) |
| E_DX Studio (`com.edx-x11.studio`) | [RBI Seedgen](https://github.com/Edx-X11/seedgen) |
| RBI Seed Board (`com.edx-x11.seedboard`) | [RBI Seedgen](https://github.com/Edx-X11/seedgen) |
| EDX Days for VRChat (`com.edx-x11.days`) | [EDX Days](https://github.com/Edx-X11/Calc-Days) |
| Daily Baa for VRChat (`com.edx-x11.dailybaa`) | [Daily Baa](https://github.com/Edx-X11/NumberGuessingGame) |
| EDX Terminal Arcade for VRChat (`com.edx-x11.arcade`) | [EDX Terminal Arcade](https://github.com/Edx-X11/edx-s-number-game) |

## How it works

Each project still publishes its own listing and package zips. `tools/build.py` reads the listings named in
`sources.json` and combines them into one `vpm.json`, leaving every download where its project put it. The
`Pages` workflow runs it on every push and every hour, so a new release appears here within the hour. If a listing can't
be read, the run fails and the last good listing stays up.

To add a project, add its listing to `sources.json`. To try it locally: `python3 tools/build.py`, then open `_site/`.

This listing's id is `xyz.etworks.vpm`, different from each project's own listing, so VCC accepts it alongside them.

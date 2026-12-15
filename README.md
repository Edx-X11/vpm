<p align="center"><img src="site/edx-logo.png" alt="E_DX logo" width="96"></p>

<h1 align="center">vpm.etworks.xyz</h1>

<p align="center">One <a href="https://vcc.docs.vrchat.com/">VRChat Creator Companion</a> listing for every VRChat package by Maddie/Matta (E_DX), rebuilt every hour from each project's own listing.</p>

<p align="center">
<a href="https://github.com/Edx-X11/vpm/actions/workflows/pages.yml"><img alt="Pages" src="https://img.shields.io/github/actions/workflow/status/Edx-X11/vpm/pages.yml?branch=main&style=for-the-badge&labelColor=160c12&color=8fd6a5&label=listing"></a>
<a href="https://vpm.etworks.xyz/"><img alt="Website" src="https://img.shields.io/badge/website-vpm.etworks.xyz-e7a3ad?style=for-the-badge&labelColor=160c12"></a>
<a href="vcc://vpm/addRepo?url=https%3A%2F%2Fvpm.etworks.xyz%2Fvpm.json"><img alt="Add to VCC" src="https://img.shields.io/badge/add%20to-VCC-b9a0f0?style=for-the-badge&labelColor=160c12"></a>
<a href="https://github.com/Edx-X11/vpm/wiki"><img alt="Wiki" src="https://img.shields.io/badge/wiki-read%20me-f3c1c9?style=for-the-badge&labelColor=160c12"></a>
</p>

**Add it to VCC:** open [vpm.etworks.xyz](https://vpm.etworks.xyz/) and click **Add to VCC**, or paste
`https://vpm.etworks.xyz/vpm.json` into **Settings → Packages → Add Repository**.

| Package | From |
|---|---|
| VideoRBI (`com.edx-x11.videorbi`) | [VideoRBI](https://github.com/Edx-X11/VideoRBI) |
| CommonRBI (`com.edx-x11.commonrbi`) | [VideoRBI](https://github.com/Edx-X11/VideoRBI) |
| E_DX Weather Board (`com.edx-x11.weatherboard`) | [EDX Live Weather](https://github.com/Edx-X11/E_DX-s-weather-script) |
| E_DX Udon Core (`com.edx-x11.udoncore`) | [RBI Seedgen](https://github.com/Edx-X11/RBI-Seedgen) |
| E_DX Studio (`com.edx-x11.studio`) | [RBI Seedgen](https://github.com/Edx-X11/RBI-Seedgen) |
| RBI Seed Board (`com.edx-x11.seedboard`) | [RBI Seedgen](https://github.com/Edx-X11/RBI-Seedgen) |
| RBI Atmos (`com.edx-x11.atmos`) | [RBI Seedgen](https://github.com/Edx-X11/RBI-Seedgen) |
| RBI BaaBucks (`com.edx-x11.baabucks`) | [RBI Seedgen](https://github.com/Edx-X11/RBI-Seedgen) |
| RBI Punked (`com.edx-x11.punked`) | [RBI Seedgen](https://github.com/Edx-X11/RBI-Seedgen) |
| RBI Weathered (`com.edx-x11.weathered`) | [RBI Seedgen](https://github.com/Edx-X11/RBI-Seedgen) |
| RBI Blocks & Cel (`com.edx-x11.blocks`) | [RBI Seedgen](https://github.com/Edx-X11/RBI-Seedgen) |
| RBI World Kit (`com.edx-x11.worldkit`) | [RBI Seedgen](https://github.com/Edx-X11/RBI-Seedgen) |
| RBI World Tools (`com.edx-x11.worldtools`) | [RBI Seedgen](https://github.com/Edx-X11/RBI-Seedgen) |
| EDX Days for VRChat (`com.edx-x11.days`) | [EDX Days](https://github.com/Edx-X11/EDX-Days) |
| Daily Baa for VRChat (`com.edx-x11.dailybaa`) | [Daily Baa](https://github.com/Edx-X11/Daily-Baa) |
| EDX Terminal Arcade for VRChat (`com.edx-x11.arcade`) | [EDX Terminal Arcade](https://github.com/Edx-X11/EDX-Terminal-Arcade) |
| RBI UnX Room (`com.edx-x11.unxroom`) | [RBI UnX WorldTools](https://github.com/Edx-X11/RBI-UnX-WorldTools) |
| RBI UnX City (`com.edx-x11.unxcity`) | [RBI UnX WorldTools](https://github.com/Edx-X11/RBI-UnX-WorldTools) |
| RBI UnX OS (`com.edx-x11.unxos`) | [RBI UnX WorldTools](https://github.com/Edx-X11/RBI-UnX-WorldTools) |

## How it works

Each project still publishes its own listing and package zips. `tools/build.py` reads the listings named in
`sources.json` and combines them into one `vpm.json`, leaving every download where its project put it. The
`Pages` workflow runs it on every push and every hour, so a new release appears here within the hour. If a listing can't
be read, the run fails and the last good listing stays up.

To add a project, add its listing to `sources.json`. To try it locally: `python3 tools/build.py`, then open `_site/`.

This listing's id is `xyz.etworks.vpm`, different from each project's own listing, so VCC accepts it alongside them.

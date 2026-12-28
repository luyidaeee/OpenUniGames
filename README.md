English · <a href="README.zh.md">Chinese</a>

# Origami Campus — Web Playtest (v0.5.0)

This folder is the Unity `6000.7.1f1` WebGL export of **Origami Campus (Community Edition v0.5.0)**. It is a pure static site: no backend, API key, or special `Content-Encoding` response headers are required.

## Play locally

- **Static server (recommended — unlocks all 16 campuses):** run `python3 -m http.server 8000` in this folder, then open `http://localhost:8000/` in a desktop browser.
- **Offline ZIP:** download this branch or folder as a ZIP, unzip it completely, and open `index.html` in desktop Chrome (the three built-in ZJSU campuses work offline; on-demand `CampusPacks/` require HTTP/HTTPS). Keep `Build/`, `CampusPacks/`, `StreamingAssets/`, and `Flight.jpg` beside `index.html`.

The initial download is about **241 MiB** (62 base64-chunked gzip blocks covering the cover, 3D soft-vinyl cast, Club Studio, History Hall, Photo Mode, and ZJSU's Xiasha, Jiaogong Road, and Tonglu campuses) and needs WebGL 2 and WebAssembly. The other **13 campuses** (GDUT × 4, YNU × 2, SCUT × 2, GDUFE × 2, XISU × 2, NCUT × 1) stream on demand from `CampusPacks/` (**31–69 MiB** each) when selected over HTTP/HTTPS. Keep the relative folder layout and exact file-name case.

Choose from 13 built-in paper and 3D soft-vinyl characters, enter a player ID, and explore 7 universities and 16 campuses. Controls are listed in the in-game settings (on GDUFE campuses press **O** for the day/night postcard album). On touch devices, play in landscape. LAN duo play, LAN Club Studio visits, and local VoiceBridge require the desktop or mobile build.

Progress (stamps, trails, and GDUFE postcards) is stored in the current browser's IndexedDB. Open the game from the same URL each time, and avoid private windows. Clearing site data removes local progress.

## North China University of Technology · Shijingshan

Open **探索模式** (Explore), go to the second page under **国内高校**, select **北方工业大学 → 石景山校区**, then load the campus and choose **直接出发**. The campus pack is about 69 MiB. Press **M** for the map, **Enter** to walk to a destination, **E** to collect a stamp and **P** on the map to open the stamp book. The campus has 80 destinations and 39 stamps.

Campus contributed by [knight02-bit](https://github.com/sangcodex/OpenUniGames/pull/45).

## Static hosting

Place this folder as-is at the root or a subdirectory of a static site (e.g. GitHub Pages `web` branch). No application server, external assets, decompression headers, or account is needed. Keep `Build/`, `CampusPacks/`, `StreamingAssets/`, and file-name case intact, and allow the site to run scripts, WebAssembly, and Blob resources.

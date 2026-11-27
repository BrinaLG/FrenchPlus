# Français Plus – B1–B2 (Deutsch → Französisch)

A separate German-language French course, with 859 vocabulary entries, 21 units, 105 grammar questions and 21 dialogues. Uses Swiss Standard German explanations and some Swiss French. CEFR levels are indicative, not formally validated. No login, no backend or payment. Text exercises are offline-capable once the web app has loaded successfully over HTTPS and the service worker has cached the files. Audio depends on installed device voices and may need internet access. Progress is local to the device; export/import is available under Fortschritt. Exact-answer exercises use model answers; alternative valid translations may not be recognised.

## Preview on your Mac
Unzip the project and open the folder in VS Code. Run `python3 -m http.server 8000` from that folder. Open http://localhost:8000 . The separate standalone HTML preview can also be opened directly, but does not install as a PWA.

## Publish for iPhone and Android
1. Create a new public GitHub repository called `francais-plus` (https://github.com/new). Do not replace the previous French Daily A1 repository.
2. Upload **the contents** of this extracted folder (not the ZIP or an enclosing folder) into the repository root. Ensure `index.html`, `style.css`, `app.js`, `data.js`, `manifest.webmanifest`, `sw.js`, and the three PNG icons are at the root. Commit to `main`.
3. In the repository, Settings → Pages → Source: Deploy from a branch → Branch: main → Folder: / (root) → Save.
4. After the Pages deployment completes, open the displayed HTTPS URL, e.g. `https://YOUR-USERNAME.github.io/francais-plus/`. Send the same URL to everyone.
5. **iPhone:** Open in Safari → Share → Add to Home Screen → Open as Web App if shown → Add. Open the app once while online.
6. **Android:** Open in Chrome → ⋮ menu → Install app (or Add to Home screen → Install, depending on version). The app also offers an installation button if the browser supports it. Open the app once while online.
7. Verify offline operation by reopening the installed app in airplane mode after the initial online visit. Audio availability may differ by device.

A PWA is not an App Store or Google Play binary. No Apple or Google developer account is needed. A native App Store/Play Store release would require additional packaging, signing, accounts, store submission and testing.

## Development
- `course.txt`: editable source lessons, vocabulary, German translations, examples and quizzes.
- `build.py`: run `python3 build.py` to regenerate `data.js` and `vocabulary.csv`.
- `app.js`: study sessions, spaced review and local progress.
- `style.css`: responsive layout.
- `manifest.webmanifest`, `sw.js`: home-screen and offline functionality.
- `vocabulary.csv`: vocabulary bank for inspection or editing outside the app.

When updating, keep the same repository URL and storage key. Preserve existing IDs if editing data (reordering/inserting vocabulary in course.txt will regenerate IDs; append-only changes or a migration are recommended). Increment the cache version in sw.js for a new release. Export progress before changing versions or devices.

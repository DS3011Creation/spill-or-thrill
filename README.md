# Spill or Thrill

Offline, pass-the-phone 18+ party game for Android, plus its website. Formerly Truth or Trouble, originally AfterHours.

| Folder | What's inside |
| --- | --- |
| [`android/`](android/) | The Android app: the Gradle project with the `app` module (Jetpack Compose UI) and the `core` module (game engine, cards and tests). See [android/README.md](android/README.md). |
| [`website/`](website/) | The static website: home, games, how to play, Closer, features, safety, FAQ, contact, privacy and terms. See [website/README.md](website/README.md). |
| [`.github/workflows/`](.github/workflows/) | `android.yml` builds and tests the app when `android/` changes. `pages.yml` publishes `website/` to GitHub Pages when run by hand (Actions > Deploy website > Run workflow). |

## Working on the app

Open the **`android/`** folder in Android Studio (File > Open, then pick `android`), not the repository root. From a terminal:

```
cd android
./gradlew :core:test           # engine tests
./gradlew :app:assembleDebug   # debug APK, needs the Android SDK
```

## Working on the website

```
python3 website/tools/build.py website   # regenerate the pages
python3 -m http.server -d website        # preview at http://localhost:8000
```

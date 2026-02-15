# 🚀 AI Smart Link Vault - Production Android App

## 📱 Overview
A production-ready Android application built with modern architecture that intelligently organizes shared links using AI classification. Save links from any app, automatically extract metadata, and let AI categorize and tag your content.

## ✨ Features

### Core Features
- ✅ **Universal Share Intent** - Save links from YouTube, Facebook, Instagram, Twitter, browsers, and any app
- ✅ **Automatic Platform Detection** - Identifies YouTube, Facebook, Instagram, Twitter, LinkedIn, TikTok, Reddit, and Web
- ✅ **Metadata Extraction** - Auto-fetches title, description, thumbnail, channel name, duration, publish date
- ✅ **AI-Powered Classification** - Uses OpenAI GPT to categorize content into 15+ categories
- ✅ **Smart Tagging** - AI generates 5-10 relevant keywords automatically
- ✅ **Confidence Scoring** - AI provides confidence percentage for classifications
- ✅ **Language Detection** - Automatically detects content language
- ✅ **Semantic Search** - Search by meaning, tags, or keywords
- ✅ **Dynamic Categories** - Platform-based, topic-based, and custom folders
- ✅ **Timeline View** - Chronological display with filters
- ✅ **Favorites System** - Mark important links
- ✅ **Analytics Dashboard** - Track saved links by platform, category, and time
- ✅ **Dark/Light Mode** - System-based theme switching
- ✅ **Offline-First** - Works without internet, syncs when online

### Architecture
- **MVVM** (Model-View-ViewModel)
- **Clean Architecture** (Data, Domain, Presentation layers)
- **Dependency Injection** with Hilt
- **Coroutines & Flow** for async operations
- **Room Database** for local persistence
- **Retrofit** for network calls
- **Jetpack Compose** for modern UI

### Tech Stack
- **Language**: Kotlin
- **Min SDK**: Android 8.0 (API 26)
- **Target SDK**: Android 14 (API 34)
- **UI**: Jetpack Compose + Material 3
- **DI**: Hilt (Dagger)
- **Database**: Room
- **Networking**: Retrofit + OkHttp
- **Image Loading**: Coil
- **AI**: OpenAI GPT-3.5-turbo
- **Metadata**: Jsoup (HTML parsing)

## 📁 Project Structure

```
AISmartLinkVault/
├── app/
│   ├── build.gradle.kts
│   ├── proguard-rules.pro
│   └── src/main/
│       ├── AndroidManifest.xml
│       ├── java/com/smartlinkvault/
│       │   ├── data/
│       │   │   ├── local/
│       │   │   │   ├── dao/          # Room DAOs
│       │   │   │   ├── entity/       # Database entities
│       │   │   │   └── database/     # Database & converters
│       │   │   ├── remote/
│       │   │   │   ├── api/          # Retrofit APIs
│       │   │   │   └── dto/          # Data Transfer Objects
│       │   │   └── repository/       # Repository implementations
│       │   ├── domain/
│       │   │   ├── model/            # Domain models
│       │   │   ├── repository/       # Repository interfaces
│       │   │   └── usecase/          # Business logic
│       │   ├── presentation/
│       │   │   ├── screens/          # Compose screens
│       │   │   ├── components/       # Reusable UI components
│       │   │   ├── viewmodel/        # ViewModels
│       │   │   ├── navigation/       # Navigation setup
│       │   │   └── theme/            # Material Theme
│       │   ├── di/                   # Hilt modules
│       │   ├── util/                 # Utilities
│       │   ├── SmartLinkVaultApp.kt  # Application class
│       │   └── MainActivity.kt       # Main activity
│       └── res/
│           ├── values/
│           │   ├── strings.xml
│           │   ├── colors.xml
│           │   └── themes.xml
│           └── xml/
│               ├── file_paths.xml
│               ├── backup_rules.xml
│               └── data_extraction_rules.xml
├── build.gradle.kts
├── settings.gradle.kts
├── gradle.properties
└── local.properties
```

## 🛠️ Setup & Installation

### Prerequisites
- **Android Studio**: Hedgehog (2023.1.1) or later
- **JDK**: 17 or higher
- **Android SDK**: API 34
- **OpenAI API Key**: Get from https://platform.openai.com/api-keys

### Step 1: Clone/Extract Project
```bash
# If you have the project archive
unzip AISmartLinkVault.zip
cd AISmartLinkVault
```

### Step 2: Configure API Keys
Edit `local.properties`:
```properties
sdk.dir=/path/to/your/android-sdk

# Required for AI features
OPENAI_API_KEY=sk-your-actual-key-here

# Optional for enhanced YouTube metadata
YOUTUBE_API_KEY=your-youtube-key-here
```

### Step 3: Sync Gradle
```bash
# In Android Studio: File > Sync Project with Gradle Files
# Or via terminal:
./gradlew sync
```

### Step 4: Build Project
```bash
# Debug build
./gradlew assembleDebug

# Release build (requires signing config)
./gradlew assembleRelease
```

### Step 5: Install on Device
```bash
# Via ADB
adb install app/build/outputs/apk/debug/app-debug.apk

# Or use Android Studio: Run > Run 'app'
```

## 🔑 API Key Setup

### OpenAI API Key
1. Go to https://platform.openai.com/api-keys
2. Create account or sign in
3. Click "Create new secret key"
4. Copy the key (starts with `sk-`)
5. Paste into `local.properties`: `OPENAI_API_KEY=sk-...`

### YouTube Data API (Optional)
1. Go to https://console.cloud.google.com
2. Create new project
3. Enable "YouTube Data API v3"
4. Create credentials (API Key)
5. Paste into `local.properties`: `YOUTUBE_API_KEY=...`

## 📱 Building APK

### Debug APK (Development)
```bash
./gradlew assembleDebug
# Output: app/build/outputs/apk/debug/app-debug.apk
```

### Release APK (Production)

#### Option 1: Create Keystore
```bash
keytool -genkey -v -keystore my-release-key.keystore \
  -alias my-key-alias -keyalg RSA -keysize 2048 -validity 10000
```

#### Option 2: Configure Signing
Edit `app/build.gradle.kts`:
```kotlin
android {
    signingConfigs {
        create("release") {
            storeFile = file("my-release-key.keystore")
            storePassword = "your-password"
            keyAlias = "my-key-alias"
            keyPassword = "your-password"
        }
    }
    buildTypes {
        release {
            signingConfig = signingConfigs.getByName("release")
            // ... rest of release config
        }
    }
}
```

#### Option 3: Build Signed APK
```bash
./gradlew assembleRelease
# Output: app/build/outputs/apk/release/app-release.apk
```

## 🎨 Key Components

### LinkItemEntity (Database)
- Stores all link metadata
- AI classification results
- User preferences (favorite, notes)
- Platform detection
- Sync status

### MetadataExtractor
- Scrapes OpenGraph metadata
- Detects platform from URL
- Extracts title, description, thumbnail
- YouTube-specific metadata

### AIClassificationService
- Integrates with OpenAI API
- Generates categories (15+ types)
- Creates smart tags (5-10 keywords)
- Provides confidence scores
- Language detection

### LinkRepository
- Orchestrates data flow
- Combines metadata + AI classification
- Manages database operations
- Provides Flow-based observables

### LinkViewModel
- UI state management
- Business logic coordination
- Exposes data streams to UI
- Handles user actions

## 🔐 Security Features
- ✅ API keys stored in BuildConfig (not in source)
- ✅ ProGuard obfuscation enabled
- ✅ Encrypted database support ready
- ✅ HTTPS-only network traffic
- ✅ No hardcoded secrets
- ✅ FileProvider for secure file sharing

## 🚦 Permissions Required
- `INTERNET` - Network access for AI and metadata
- `ACCESS_NETWORK_STATE` - Check connectivity
- `READ_EXTERNAL_STORAGE` - Import backups (Android 12-)
- `WRITE_EXTERNAL_STORAGE` - Export data (Android 9-)
- `GET_ACCOUNTS` - Google Drive backup
- `POST_NOTIFICATIONS` - Backup notifications (Android 13+)

## 📊 AI Categories
The app classifies links into these categories:
- Education
- Finance
- Programming
- Religion
- Entertainment
- News
- Health
- Sports
- Technology
- Motivation
- Business
- Science
- Travel
- Food
- Music
- Art
- Gaming
- Fashion
- Politics
- Other

## 🐛 Troubleshooting

### Build Fails
- **Java Version**: Ensure JDK 17 is installed
- **Gradle Sync**: Try `./gradlew clean build`
- **Dependency Issues**: Update Android Studio & SDK

### API Key Not Working
- Check key starts with `sk-` for OpenAI
- Verify no extra spaces in `local.properties`
- Rebuild project after changing keys

### Share Intent Not Appearing
- Reinstall app completely
- Check `AndroidManifest.xml` has `<intent-filter>` for `ACTION_SEND`
- Clear default app associations

### Metadata Not Loading
- Check internet connection
- Some sites block scraping (normal behavior)
- Fallback to basic title extraction

## 🔄 Future Enhancements
- [ ] Google Drive automatic backup
- [ ] Export to PDF/Excel/Word
- [ ] Bulk operations
- [ ] Advanced analytics with charts
- [ ] AI weekly digest
- [ ] AI "Why did I save this?" recall
- [ ] Multi-language support
- [ ] Widget support
- [ ] Watch later reminders

## 📄 License
This project is provided as-is for educational and commercial use.

## 🤝 Contributing
This is a production-ready template. Customize as needed:
1. Change package name in `build.gradle.kts`
2. Update app name in `strings.xml`
3. Replace icons in `mipmap-*` folders
4. Modify theme colors in `Theme.kt`

## 📞 Support
For issues or questions:
1. Check the troubleshooting section
2. Review Android Studio build output
3. Verify API key configuration
4. Check device logs: `adb logcat`

## 🎯 Production Checklist
- [ ] Configure release signing
- [ ] Update app version in `build.gradle.kts`
- [ ] Test on multiple devices
- [ ] Test share intent from various apps
- [ ] Verify AI classification accuracy
- [ ] Test offline functionality
- [ ] Review ProGuard rules
- [ ] Optimize image loading
- [ ] Add crash reporting (Firebase Crashlytics)
- [ ] Set up CI/CD pipeline

---

**Built with ❤️ using Kotlin, Jetpack Compose, and AI**

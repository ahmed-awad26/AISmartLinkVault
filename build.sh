#!/bin/bash

# AI Smart Link Vault - Build Script
# This script helps build the Android APK

set -e

PROJECT_DIR="/home/claude/AISmartLinkVault"
cd "$PROJECT_DIR"

echo "================================="
echo "AI Smart Link Vault Build Script"
echo "================================="
echo ""

# Check if Android SDK is configured
if [ ! -f "local.properties" ]; then
    echo "⚠️  local.properties not found"
    echo "Creating template..."
    cat > local.properties << 'EOF'
sdk.dir=/opt/android-sdk
OPENAI_API_KEY=your_openai_api_key_here
YOUTUBE_API_KEY=your_youtube_api_key_here
EOF
    echo "✅ Created local.properties template"
    echo "⚠️  Please edit local.properties and add your API keys"
    exit 1
fi

echo "📋 Project Summary:"
echo "-------------------"
echo "Package: com.smartlinkvault"
echo "Min SDK: 26 (Android 8.0)"
echo "Target SDK: 34 (Android 14)"
echo "Version: 1.0.0"
echo ""

echo "🔧 Build Options:"
echo "1. Debug APK (Quick build for testing)"
echo "2. Release APK (Optimized, requires signing)"
echo "3. Clean build"
echo "4. List all tasks"
echo "5. Check project structure"
echo ""

read -p "Select option (1-5): " option

case $option in
    1)
        echo ""
        echo "🔨 Building Debug APK..."
        echo "------------------------"
        ./gradlew assembleDebug
        
        if [ $? -eq 0 ]; then
            APK_PATH="app/build/outputs/apk/debug/app-debug.apk"
            if [ -f "$APK_PATH" ]; then
                SIZE=$(du -h "$APK_PATH" | cut -f1)
                echo ""
                echo "✅ Build successful!"
                echo "📦 APK Location: $APK_PATH"
                echo "📊 Size: $SIZE"
                echo ""
                echo "To install:"
                echo "  adb install $APK_PATH"
            fi
        else
            echo "❌ Build failed. Check errors above."
            exit 1
        fi
        ;;
    
    2)
        echo ""
        echo "🔨 Building Release APK..."
        echo "--------------------------"
        echo "⚠️  Make sure you have configured signing in app/build.gradle.kts"
        read -p "Continue? (y/n): " confirm
        
        if [ "$confirm" = "y" ]; then
            ./gradlew assembleRelease
            
            if [ $? -eq 0 ]; then
                APK_PATH="app/build/outputs/apk/release/app-release.apk"
                if [ -f "$APK_PATH" ]; then
                    SIZE=$(du -h "$APK_PATH" | cut -f1)
                    echo ""
                    echo "✅ Build successful!"
                    echo "📦 APK Location: $APK_PATH"
                    echo "📊 Size: $SIZE"
                fi
            else
                echo "❌ Build failed. Check signing configuration."
                exit 1
            fi
        fi
        ;;
    
    3)
        echo ""
        echo "🧹 Cleaning project..."
        ./gradlew clean
        echo "✅ Clean complete"
        ;;
    
    4)
        echo ""
        echo "📋 Available Gradle tasks:"
        ./gradlew tasks
        ;;
    
    5)
        echo ""
        echo "📁 Project Structure:"
        tree -L 3 -I 'build|.gradle|.idea' || find . -maxdepth 3 -type d | grep -v '.gradle\|build\|.idea'
        ;;
    
    *)
        echo "❌ Invalid option"
        exit 1
        ;;
esac

echo ""
echo "✨ Done!"

# Launcher Icon Creation Guide

## Quick Setup
Place your app icon in the following directories:

- res/mipmap-hdpi/ic_launcher.png (72x72px)
- res/mipmap-mdpi/ic_launcher.png (48x48px)  
- res/mipmap-xhdpi/ic_launcher.png (96x96px)
- res/mipmap-xxhdpi/ic_launcher.png (144x144px)
- res/mipmap-xxxhdpi/ic_launcher.png (192x192px)

And round versions:
- res/mipmap-hdpi/ic_launcher_round.png (72x72px)
- res/mipmap-mdpi/ic_launcher_round.png (48x48px)
- res/mipmap-xhdpi/ic_launcher_round.png (96x96px)
- res/mipmap-xxhdpi/ic_launcher_round.png (144x144px)
- res/mipmap-xxxhdpi/ic_launcher_round.png (192x192px)

## Use Android Studio Asset Studio
1. Right-click res folder
2. New > Image Asset
3. Select "Launcher Icons (Adaptive and Legacy)"
4. Upload your icon image
5. Click Next > Finish

## Or Use Online Tool
- https://romannurik.github.io/AndroidAssetStudio/icons-launcher.html
- Upload your icon
- Download generated files
- Extract into res/ folder

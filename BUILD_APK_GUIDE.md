# 📱 دليل بناء ملف APK - AI Smart Link Vault

## 🎯 الخطوات المطلوبة لبناء التطبيق

### المتطلبات الأساسية:
1. **Android Studio** (آخر إصدار)
2. **JDK 17** أو أحدث
3. **Android SDK API 34**
4. **مفتاح OpenAI API** (اختياري للميزات الذكية)

---

## 📥 الطريقة 1: البناء باستخدام Android Studio (الأسهل)

### الخطوة 1: فتح المشروع
1. افتح Android Studio
2. اختر **File → Open**
3. حدد مجلد `AISmartLinkVault`
4. انقر **OK**
5. انتظر تحميل Gradle (قد يستغرق 5-10 دقائق في المرة الأولى)

### الخطوة 2: تكوين المفاتيح (اختياري)
افتح ملف `local.properties` وأضف:
```properties
sdk.dir=/path/to/android/sdk

# اختياري - لميزات AI
OPENAI_API_KEY=sk-your-key-here
```

### الخطوة 3: بناء APK
**للنسخة التجريبية (Debug):**
1. من القائمة: **Build → Build Bundle(s) / APK(s) → Build APK(s)**
2. انتظر حتى يظهر إشعار "APK(s) generated successfully"
3. انقر **locate** لفتح مجلد الـ APK
4. الملف في: `app/build/outputs/apk/debug/app-debug.apk`

**للنسخة النهائية (Release):**
1. من القائمة: **Build → Generate Signed Bundle / APK**
2. اختر **APK**
3. انقر **Next**
4. أنشئ keystore جديد أو استخدم موجود
5. اتبع التعليمات
6. الملف في: `app/build/outputs/apk/release/app-release.apk`

---

## 🖥️ الطريقة 2: البناء من Terminal/Command Line

### لنظام Windows:
```cmd
cd AISmartLinkVault

# بناء نسخة Debug
gradlew.bat assembleDebug

# بناء نسخة Release
gradlew.bat assembleRelease
```

### لنظام Mac/Linux:
```bash
cd AISmartLinkVault

# إعطاء صلاحيات التنفيذ
chmod +x gradlew

# بناء نسخة Debug
./gradlew assembleDebug

# بناء نسخة Release
./gradlew assembleRelease
```

---

## 📦 مواقع ملفات APK

بعد البناء الناجح:

**Debug APK:**
```
AISmartLinkVault/app/build/outputs/apk/debug/app-debug.apk
```
- حجم تقريبي: 15-25 MB
- جاهز للتثبيت مباشرة
- يحتوي على معلومات التصحيح

**Release APK:**
```
AISmartLinkVault/app/build/outputs/apk/release/app-release.apk
```
- حجم أصغر (مُحسّن)
- يحتاج توقيع رقمي
- جاهز للنشر

---

## 📲 تثبيت APK على الهاتف

### الطريقة 1: من Android Studio
1. وصّل هاتفك بالكمبيوتر (USB)
2. فعّل "تصحيح USB" في إعدادات المطور
3. في Android Studio: **Run → Run 'app'**

### الطريقة 2: نقل ملف APK
1. انقل ملف `app-debug.apk` للهاتف
2. افتح الملف من مدير الملفات
3. اسمح بتثبيت التطبيقات من مصادر غير معروفة
4. انقر **تثبيت**

### الطريقة 3: باستخدام ADB
```bash
# تثبيت APK
adb install app/build/outputs/apk/debug/app-debug.apk

# أو إذا كان التطبيق مثبتاً مسبقاً
adb install -r app/build/outputs/apk/debug/app-debug.apk
```

---

## 🔧 حل المشاكل الشائعة

### ❌ المشكلة: "SDK location not found"
**الحل:**
```properties
# أضف في local.properties
sdk.dir=C:\\Users\\YourName\\AppData\\Local\\Android\\Sdk  # Windows
sdk.dir=/Users/YourName/Library/Android/sdk                # Mac
sdk.dir=/home/yourname/Android/Sdk                         # Linux
```

### ❌ المشكلة: "Gradle sync failed"
**الحل:**
1. File → Invalidate Caches → Invalidate and Restart
2. حذف مجلد `.gradle` من المشروع
3. أعد فتح المشروع

### ❌ المشكلة: "Unsupported class file major version 61"
**الحل:**
- ثبّت JDK 17 أو أحدث
- في Android Studio: File → Project Structure → SDK Location
- اختر JDK 17

### ❌ المشكلة: "Build failed with unknown error"
**الحل:**
```bash
# نظّف المشروع
./gradlew clean

# أعد البناء
./gradlew assembleDebug
```

---

## ✅ التحقق من نجاح البناء

بعد البناء الناجح، يجب أن ترى:
```
BUILD SUCCESSFUL in 2m 45s
234 actionable tasks: 234 executed
```

وسيكون ملف APK موجوداً في المسار المحدد أعلاه.

---

## 🎨 تخصيص التطبيق قبل البناء

### تغيير اسم التطبيق:
```xml
<!-- في app/src/main/res/values/strings.xml -->
<string name="app_name">اسمك الخاص</string>
```

### تغيير أيقونة التطبيق:
1. ضع الأيقونات الجديدة في:
   - `app/src/main/res/mipmap-hdpi/`
   - `app/src/main/res/mipmap-mdpi/`
   - `app/src/main/res/mipmap-xhdpi/`
   - `app/src/main/res/mipmap-xxhdpi/`
   - `app/src/main/res/mipmap-xxxhdpi/`

### تغيير الألوان:
```xml
<!-- في app/src/main/res/values/colors.xml -->
<color name="purple_500">#FF6200EE</color>
<color name="purple_700">#FF3700B3</color>
<color name="teal_200">#FF03DAC5</color>
```

---

## 🚀 نشر التطبيق على Google Play

1. **إنشاء حساب المطور** على Google Play Console
2. **بناء Release APK موقّع**
3. **إنشاء قائمة المتجر:**
   - لقطات شاشة (8 على الأقل)
   - وصف التطبيق
   - أيقونة عالية الدقة
   - صورة مميزة
4. **رفع APK**
5. **ملء سياسة الخصوصية**
6. **إرسال للمراجعة**

---

## 📊 معلومات إضافية

**معلومات المشروع:**
- Package Name: `com.smartlinkvault`
- Version: 1.0.0
- Min SDK: 26 (Android 8.0)
- Target SDK: 34 (Android 14)
- Language: Kotlin
- Architecture: MVVM + Clean Architecture

**التقنيات المستخدمة:**
- Jetpack Compose (UI)
- Room Database
- Hilt (Dependency Injection)
- Retrofit (Networking)
- Coroutines & Flow
- OpenAI API Integration

---

## 💡 نصائح مهمة

1. **للاختبار:** استخدم Debug APK
2. **للنشر:** استخدم Release APK موقّع
3. **حفظ Keystore:** احتفظ بنسخة آمنة من ملف keystore
4. **تحديث الإصدارات:** زد رقم versionCode عند كل تحديث
5. **اختبار شامل:** اختبر على أجهزة متعددة قبل النشر

---

## 🆘 الدعم

إذا واجهت مشاكل:
1. تحقق من ملف `README.md`
2. راجع الأخطاء في Logcat
3. تأكد من تثبيت جميع المتطلبات
4. أعد بناء المشروع من الصفر

---

**✨ بالتوفيق في بناء تطبيقك! ✨**

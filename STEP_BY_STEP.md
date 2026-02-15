# 🎯 دليل البدء السريع - خطوة بخطوة

## للحصول على ملف APK في 10 دقائق

---

### 📥 الخطوة 1: تحميل المشروع
```
✅ حمّل ملف: AISmartLinkVault_Complete.zip
✅ فك الضغط في أي مكان
```

---

### 💻 الخطوة 2: تثبيت Android Studio

**إذا لم يكن مثبتاً:**
1. اذهب إلى: https://developer.android.com/studio
2. حمّل Android Studio
3. ثبّت البرنامج (سيستغرق 10-15 دقيقة)
4. افتح Android Studio لأول مرة
5. اتبع معالج الإعداد

**إذا كان مثبتاً بالفعل:**
✅ انتقل للخطوة 3

---

### 📂 الخطوة 3: فتح المشروع

```
1. افتح Android Studio

2. من الشاشة الترحيبية:
   - انقر "Open"

3. أو من القوائم:
   - File → Open

4. اختر مجلد:
   - AISmartLinkVault

5. انقر: OK

6. انتظر... ⏳
   (Gradle Sync قد يستغرق 3-10 دقائق أول مرة)
```

---

### ⚙️ الخطوة 4: تكوين المشروع (اختياري)

**إضافة مفتاح OpenAI (للميزات الذكية):**

افتح ملف: `local.properties`

أضف السطر:
```properties
OPENAI_API_KEY=sk-your-openai-key-here
```

**إذا لم يكن لديك مفتاح:**
- التطبيق سيعمل بدون AI
- يمكنك الحصول على مفتاح من: https://platform.openai.com

---

### 🔨 الخطوة 5: بناء APK

**الطريقة الأولى - من القوائم:**
```
1. Build → Build Bundle(s) / APK(s) → Build APK(s)

2. انتظر البناء... ⏳

3. سيظهر إشعار: "APK(s) generated successfully"

4. انقر: locate

5. سيفتح مجلد الـ APK
```

**الطريقة الثانية - من Terminal:**
```bash
# افتح Terminal في Android Studio
# View → Tool Windows → Terminal

# اكتب:
./gradlew assembleDebug

# في Windows:
gradlew.bat assembleDebug
```

---

### 📱 الخطوة 6: العثور على APK

**الموقع:**
```
AISmartLinkVault/
  └── app/
      └── build/
          └── outputs/
              └── apk/
                  └── debug/
                      └── app-debug.apk  ← هنا! 🎉
```

**معلومات الملف:**
- الاسم: `app-debug.apk`
- الحجم: ~15-25 MB
- جاهز للتثبيت ✅

---

### 📲 الخطوة 7: تثبيت على الهاتف

**طريقة 1: نقل مباشر**
```
1. انقل ملف app-debug.apk للهاتف
   (عبر USB أو Google Drive أو البلوتوث)

2. افتح الملف من مدير الملفات

3. اضغط "تثبيت"

4. إذا طُلب منك:
   - اسمح بـ "التثبيت من مصادر غير معروفة"

5. انتظر التثبيت... ⏳

6. تم! 🎉
```

**طريقة 2: من Android Studio**
```
1. وصّل هاتفك بالكمبيوتر (USB)

2. فعّل "تصحيح USB" في هاتفك:
   - الإعدادات → حول الهاتف
   - اضغط "رقم البناء" 7 مرات
   - ارجع → خيارات المطور
   - فعّل "تصحيح USB"

3. في Android Studio:
   - اختر جهازك من القائمة
   - اضغط زر Play الأخضر ▶️

4. التطبيق سيُثبّت تلقائياً!
```

**طريقة 3: ADB**
```bash
adb install app/build/outputs/apk/debug/app-debug.apk
```

---

### ✅ الخطوة 8: التحقق من التثبيت

**افتح التطبيق:**
```
1. ابحث عن أيقونة "AI Smart Link Vault"

2. افتح التطبيق

3. يجب أن تظهر الشاشة الرئيسية ✅
```

**اختبار Share Intent:**
```
1. افتح YouTube

2. اختر أي فيديو

3. اضغط زر المشاركة

4. يجب أن يظهر "AI Smart Link Vault" في القائمة ✅

5. اختره وشارك الرابط

6. سيفتح التطبيق تلقائياً ✅
```

---

## 🎉 مبروك!

التطبيق الآن:
- ✅ مثبت على هاتفك
- ✅ جاهز للاستخدام
- ✅ يظهر في قائمة المشاركة
- ✅ يمكنه حفظ الروابط

---

## 🚨 إذا واجهت مشاكل

### مشكلة: Gradle Sync Failed
```
الحل:
1. File → Invalidate Caches → Invalidate and Restart
2. أعد فتح المشروع
```

### مشكلة: SDK not found
```
الحل:
1. Tools → SDK Manager
2. ثبّت Android 14.0 (API 34)
3. ثبّت Build Tools 34.0.0
```

### مشكلة: JDK Version Wrong
```
الحل:
1. File → Project Structure
2. SDK Location
3. اختر JDK 17 أو أحدث
```

### مشكلة: Build Failed
```
الحل:
1. ./gradlew clean
2. Build → Rebuild Project
```

---

## 📚 للمزيد من المساعدة

اقرأ الملفات التالية:
- `BUILD_APK_GUIDE.md` - دليل مفصل
- `ARABIC_GUIDE.md` - شرح كامل بالعربية
- `INSTALLATION_GUIDE.md` - دليل التثبيت
- `README.md` - التوثيق الكامل

---

## 🎯 ملخص الخطوات

```
1. حمّل المشروع ✅
   ↓
2. ثبّت Android Studio ✅
   ↓
3. افتح المشروع ✅
   ↓
4. انتظر Gradle Sync ✅
   ↓
5. Build → Build APK ✅
   ↓
6. ملف APK جاهز! 🎉
   ↓
7. ثبّت على الهاتف ✅
   ↓
8. استمتع! 🚀
```

---

**الوقت الإجمالي: 10-15 دقيقة**
**الصعوبة: سهل جداً**
**النتيجة: تطبيق Android احترافي! 🎉**

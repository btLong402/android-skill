---
description: Bảo vệ secrets, user data, network flows cho Android
globs: "**/*.kt"
---

# Rule: Security

> Kích hoạt: Khi xử lý authentication, storage, hoặc network

## Nguyên tắc: Security by Default

### Bắt buộc

| Tình huống | Cách xử lý |
|------------|------------|
| Lưu token/credentials | `EncryptedSharedPreferences` hoặc Android Keystore |
| API calls | HTTPS only, Certificate Pinning khi cần |
| Secrets (API keys) | `local.properties` + BuildConfig, KHÔNG commit vào git |
| User data | Encryption at rest với AndroidX Security |
| Deep links | Validate intent data trước khi xử lý |
| WebView | Disable JavaScript nếu không cần, validate URLs |

### Cấm

| ❌ Sai | ✅ Đúng |
|--------|---------|
| `SharedPreferences` cho token | `EncryptedSharedPreferences` |
| Hardcode API key trong source | `BuildConfig.API_KEY` từ `local.properties` |
| HTTP (không TLS) | HTTPS only, Network Security Config |
| Log sensitive data | Chỉ log non-PII, strip logs ở release |
| `android:exported="true"` không filter | Intent filter cụ thể hoặc `exported="false"` |

### Code Example

```kotlin
// ✅ Secure token storage
val masterKey = MasterKey.Builder(context)
    .setKeyScheme(MasterKey.KeyScheme.AES256_GCM)
    .build()

val securePrefs = EncryptedSharedPreferences.create(
    context, "secure_prefs", masterKey,
    EncryptedSharedPreferences.PrefKeyEncryptionScheme.AES256_SIV,
    EncryptedSharedPreferences.PrefValueEncryptionScheme.AES256_GCM
)
```

> 🔴 **Không bao giờ commit secrets vào git.** Dùng `local.properties` và `.gitignore`.

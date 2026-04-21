---
description: Thiết kế network flows resilient với retry, timeout, backoff
globs: "**/*.kt"
---

# Rule: Network Resiliency

> Kích hoạt: Khi viết API calls, network operations, hoặc data sync

## Nguyên tắc: Mạng luôn có thể fail

### Bắt buộc

| Quy tắc | Giải pháp |
|---------|-----------|
| **Timeout** | Set connect/read/write timeout (15s/30s/30s) |
| **Retry** | Exponential backoff cho idempotent requests |
| **Cancellation** | Respect coroutine cancellation, cancel khi scope cleared |
| **Error mapping** | Map HttpException → domain errors cụ thể |
| **Connectivity check** | Kiểm tra network state trước heavy operations |

### Pattern chuẩn

```kotlin
// ✅ OkHttp với timeout
val client = OkHttpClient.Builder()
    .connectTimeout(15, TimeUnit.SECONDS)
    .readTimeout(30, TimeUnit.SECONDS)
    .writeTimeout(30, TimeUnit.SECONDS)
    .addInterceptor(AuthInterceptor(tokenProvider))
    .addInterceptor(HttpLoggingInterceptor().apply {
        level = if (BuildConfig.DEBUG) Level.BODY else Level.NONE
    })
    .build()

// ✅ Retry with exponential backoff
suspend fun <T> retryWithBackoff(
    times: Int = 3,
    initialDelay: Long = 1000,
    factor: Double = 2.0,
    block: suspend () -> T,
): T {
    var currentDelay = initialDelay
    repeat(times - 1) {
        try { return block() }
        catch (e: Exception) {
            if (e is CancellationException) throw e
            delay(currentDelay)
            currentDelay = (currentDelay * factor).toLong()
        }
    }
    return block() // Last attempt
}
```

> 🔴 **Không giả định mạng luôn OK.** Thiết kế cho worst case: mất kết nối giữa chừng.

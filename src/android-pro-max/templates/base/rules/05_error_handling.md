---
description: Xử lý lỗi, Try-catch, Result pattern, Không fail im lặng
globs: "**/*.kt"
---

# Rule: Error Handling

> Kích hoạt: Khi viết logic xử lý dữ liệu, API calls, hoặc coroutine operations

## Nguyên tắc: Không bao giờ fail im lặng

### Bắt buộc

| Tình huống | Cách xử lý |
|------------|------------|
| API call | Luôn wrap trong `try-catch`, log lỗi, hiển thị message cho user |
| Parse JSON/data | Dùng `runCatching` hoặc `try-catch`, KHÔNG để crash |
| File I/O | Handle `IOException` cụ thể |
| Navigation args | Validate params trước khi dùng |
| Coroutine cancellation | Không nuốt `CancellationException` |

### Pattern chuẩn

```kotlin
// ✅ Structured error handling with sealed result
suspend fun fetchUser(id: String): Result<User> {
    return try {
        val response = api.getUser(id)
        Result.success(User.fromDto(response))
    } catch (e: HttpException) {
        Log.e("UserRepo", "API failed", e)
        Result.failure(e.toAppError())
    } catch (e: CancellationException) {
        throw e // Never swallow coroutine cancellation
    } catch (e: Exception) {
        Log.e("UserRepo", "Unexpected", e)
        Result.failure(AppError.Unexpected(e))
    }
}
```

### Cấm

| ❌ Sai | Lý do |
|--------|-------|
| `catch (e: Exception) {}` (empty catch) | Nuốt lỗi, debug nightmare |
| `println(e)` | Dùng `Log.e()` hoặc structured logging |
| Throw generic `Exception("Error")` | Tạo sealed exceptions có context |
| Ignore `CancellationException` | Phá vỡ structured concurrency |
| Catch `Throwable` without rethrow | Có thể nuốt cả `OutOfMemoryError` |

> 🔴 **Mỗi `try` phải có `catch` có ý nghĩa.** Log + User message + Recovery action.

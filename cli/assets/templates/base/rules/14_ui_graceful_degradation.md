---
description: Giữ UI functional khi partial failures, fallback composables
globs: "**/*.kt"
---

# Rule: Graceful Degradation

> Kích hoạt: Khi viết UI hiển thị remote data, images, hoặc complex content

## Nguyên tắc: Không bao giờ blank screen hoặc crash

### Bắt buộc

| Tình huống | Fallback |
|------------|----------|
| Image load fail | Placeholder → error icon |
| API error | Error composable + retry button |
| Empty list | Empty state composable (icon + message + CTA) |
| Partial data | Hiển thị fields có data, ẩn fields thiếu |
| Network timeout | Cached data + "Đang offline" banner |

### Sealed UiState Pattern

```kotlin
// ✅ Sealed UI state covers all cases
sealed interface UiState<out T> {
    data object Loading : UiState<Nothing>
    data class Success<T>(val data: T) : UiState<T>
    data class Error(val message: String) : UiState<Nothing>
    data object Empty : UiState<Nothing>
}

// ✅ Composable handles all states
@Composable
fun <T> StateHandler(
    state: UiState<T>,
    onRetry: () -> Unit,
    content: @Composable (T) -> Unit,
) {
    when (state) {
        is UiState.Loading -> LoadingIndicator()
        is UiState.Success -> content(state.data)
        is UiState.Error -> ErrorScreen(state.message, onRetry)
        is UiState.Empty -> EmptyState()
    }
}
```

### Reusable Error/Placeholder Composables

- `LoadingIndicator()` — Shared loading across app
- `ErrorScreen(message, onRetry)` — Error + retry action
- `EmptyState(icon, title, subtitle, action)` — Empty list/search
- `ImageWithFallback(url, placeholder, error)` — Image with states

> 🔴 **User thấy blank screen = app hỏng.** Luôn có fallback cho mọi trạng thái.

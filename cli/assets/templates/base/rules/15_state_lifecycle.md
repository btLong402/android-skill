---
description: Respect Android lifecycle, configuration changes, process death
globs: "**/*.kt"
---

# Rule: State Lifecycle

> Kích hoạt: Khi quản lý state qua rotation, background, process death

## Nguyên tắc: State phải survive đúng cách

### Lifecycle-Aware State

| Sự kiện | Giải pháp |
|---------|-----------|
| **Configuration change** (rotation) | ViewModel giữ state tự động |
| **App backgrounded** | `rememberSaveable` cho UI state |
| **Process death** | `SavedStateHandle` trong ViewModel |
| **Navigation back** | Restore state từ ViewModel hoặc SavedStateHandle |
| **Coroutine scope** | Dùng `viewModelScope`, tự cancel khi ViewModel cleared |

### SavedStateHandle Pattern

```kotlin
// ✅ State survives process death
class SearchViewModel(
    private val savedStateHandle: SavedStateHandle,
    private val searchUseCase: SearchUseCase,
) : ViewModel() {

    val query = savedStateHandle.getStateFlow("query", "")

    fun onQueryChanged(newQuery: String) {
        savedStateHandle["query"] = newQuery
        performSearch(newQuery)
    }
}
```

### Lifecycle Collection

```kotlin
// ✅ Lifecycle-aware Flow collection in Compose
@Composable
fun ProfileScreen(viewModel: ProfileViewModel = hiltViewModel()) {
    val uiState by viewModel.uiState.collectAsStateWithLifecycle()
    // UI responds to state changes, stops collecting when not visible
}
```

### Cấm

| ❌ Sai | ✅ Đúng |
|--------|---------|
| Giữ Activity/Context reference trong ViewModel | Dùng `Application` context nếu cần |
| Collect Flow trong `onCreate` không cancel | `collectAsStateWithLifecycle()` |
| Static mutable state | ViewModel scoped state |
| `GlobalScope.launch` | `viewModelScope.launch` |
| Forget to handle `onCleared()` | Clean up resources in `onCleared()` |

> 🔴 **Test process death:** Developer Options → "Don't keep activities" → verify state restore.

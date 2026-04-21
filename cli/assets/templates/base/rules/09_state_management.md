---
description: Quản lý state theo cấp độ (Native-first), ViewModel + StateFlow
globs: "**/*.kt"
---

# Rule: State Management

> Kích hoạt: Khi quản lý state trong composable, screen, hoặc app-level

## Nguyên tắc: Native-First, Escalate khi cần

## Architecture-Aware Policy

1. **Mặc định (code mới):** Follow Clean Architecture, state đặt ở presentation layer (ViewModel).
2. **Maintenance dự án cũ:** Giữ nguyên state stack hiện có của module (LiveData, RxJava, Flow...), không ép migrate nếu không có yêu cầu rõ ràng.
3. **Feature mới trong module cũ:** Ưu tiên giống pattern state của module đó để giảm chi phí maintain.

### Hierarchy (Ưu tiên từ trên xuống)

| Level | Giải pháp | Khi nào dùng |
|-------|-----------|-------------|
| 1️⃣ | `remember { mutableStateOf() }` | UI state đơn giản (toggle, counter) |
| 2️⃣ | `rememberSaveable` | State cần survive configuration changes |
| 3️⃣ | `ViewModel` + `StateFlow` | Screen-level state với business logic |
| 4️⃣ | `ViewModel` + `MutableState` | Compose-specific screen state |
| 5️⃣ | Shared ViewModel / Navigation Args | State giữa nhiều screens |

### Mapping theo kiến trúc

| Kiến trúc | State owner ưu tiên |
|----------|----------------------|
| Clean Architecture | ViewModel + StateFlow |
| MVVM | ViewModel + LiveData/StateFlow |
| MVI | ViewModel + Intent/State reducer |
| Legacy Activity | Local state scoped Activity/Fragment |

### Quy tắc cứng

| ❌ Sai | ✅ Đúng |
|--------|---------|
| MutableStateFlow exposed trực tiếp | Private `_uiState`, public `uiState: StateFlow` |
| Mutable state trong composable cho complex logic | ViewModel + immutable UiState |
| Global state cho state chỉ 1 screen dùng | Local state trong ViewModel scoped |
| Mutable data class | Immutable data class + `copy()` |

### Pattern chuẩn

```kotlin
// ✅ Standard: ViewModel + StateFlow + Immutable UiState
data class LoginUiState(
    val email: String = "",
    val password: String = "",
    val isLoading: Boolean = false,
    val error: String? = null,
)

class LoginViewModel(
    private val authRepository: AuthRepository,
) : ViewModel() {
    private val _uiState = MutableStateFlow(LoginUiState())
    val uiState: StateFlow<LoginUiState> = _uiState.asStateFlow()

    fun onEmailChanged(value: String) {
        _uiState.update { it.copy(email = value) }
    }
}
```

> ⚠️ **Không tự ý thay state framework của dự án cũ.** Chỉ escalate (migrate) khi user yêu cầu rõ ràng.

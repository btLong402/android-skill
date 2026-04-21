---
description: Quy ước đặt tên Kotlin, Android resources, module naming
globs: "**/*.kt"
---

# Rule: Naming & Conventions

> Kích hoạt: Khi tạo files, classes, functions, resources mới

## Nguyên tắc: Rõ nghĩa, nhất quán, dự đoán được

### Kotlin Naming

| Loại | Convention | Ví dụ |
|------|-----------|-------|
| **Class/Interface** | PascalCase, danh từ | `UserRepository`, `LoginViewModel` |
| **Function** | camelCase, động từ | `fetchUser()`, `validateEmail()` |
| **Property** | camelCase | `userName`, `isLoading` |
| **Constant** | SCREAMING_SNAKE_CASE | `MAX_RETRY_COUNT`, `BASE_URL` |
| **Package** | lowercase, no underscore | `com.example.feature.login` |
| **File** | Match primary type | `UserRepository.kt`, `LoginScreen.kt` |

### Android-Specific Naming

| Loại | Convention | Ví dụ |
|------|-----------|-------|
| **Activity** | `[Feature]Activity` | `LoginActivity`, `MainActivity` |
| **Fragment** | `[Feature]Fragment` | `ProfileFragment` |
| **ViewModel** | `[Feature]ViewModel` | `LoginViewModel` |
| **Screen (Compose)** | `[Feature]Screen` | `LoginScreen`, `HomeScreen` |
| **Component (Compose)** | PascalCase mô tả | `UserCard`, `SearchBar` |
| **UseCase** | `[Action][Entity]UseCase` | `GetUserUseCase`, `ValidateEmailUseCase` |
| **Repository** | `[Entity]Repository` | `UserRepository`, `AuthRepository` |
| **DataSource** | `[Entity][Type]DataSource` | `UserRemoteDataSource`, `UserLocalDataSource` |

### Resource Naming

| Loại | Convention | Ví dụ |
|------|-----------|-------|
| **Layout** | `[type]_[feature]` | `activity_login`, `fragment_profile` |
| **String** | `[feature]_[description]` | `login_title`, `profile_edit_button` |
| **Drawable** | `[type]_[description]` | `ic_arrow_back`, `bg_gradient_blue` |
| **Color** | `[usage]_[shade]` | `primary_500`, `text_secondary` |
| **Dimen** | `[type]_[size]` | `margin_medium`, `text_body` |

### Layer-Specific File Structure

| Layer | Folder | File Pattern |
|-------|--------|-------------|
| Presentation | `feature/[name]/presentation/` | `[Feature]Screen.kt`, `[Feature]ViewModel.kt` |
| Domain | `feature/[name]/domain/` | `[Entity].kt`, `[Action]UseCase.kt` |
| Data | `feature/[name]/data/` | `[Entity]Repository.kt`, `[Entity]Dto.kt` |
| Core UI | `core/ui/` | `AppButton.kt`, `SearchBar.kt` |
| Core Util | `core/util/` | `DateUtils.kt`, `Extensions.kt` |

### Quy tắc cứng

| ❌ Sai | ✅ Đúng |
|--------|---------|
| `Util.kt` (quá chung) | `DateUtils.kt`, `StringExtensions.kt` |
| `Data.kt` (mơ hồ) | `UserDto.kt`, `LoginResponse.kt` |
| `Helper.kt` | Extension functions trong file mô tả rõ |
| `myFun()` | `validateUserInput()` |
| `process()` | `transformDtoToEntity()` |

> 🔴 **Tên phải tự giải thích.** Nếu cần comment để hiểu tên, tên đó chưa đủ rõ.

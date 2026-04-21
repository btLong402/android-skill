---
description: Tiêu chuẩn Code Quality, Think-Before-Code, Hard Constraints cho Android/Kotlin
globs: "**/*.kt"
---

# Rule: Code Quality & Hard Constraints

> Kích hoạt: Khi tạo/chỉnh sửa files `.kt`

## Architecture Policy

- **Mặc định:** Code mới follow **Clean Architecture** (UI/Presentation -> Domain -> Data).
- **Maintenance dự án cũ:** Follow kiến trúc đang có (MVC/MVVM/Layered), không ép đổi framework state/architecture nếu user không yêu cầu.
- **Nguyên tắc bất biến:** Không trộn concerns, không logic leakage, refactor tăng dần theo từng feature.

## Think-Before-Code Protocol

**TRƯỚC KHI tạo file mới hoặc viết composable/class**, bạn PHẢI trả lời 5 câu hỏi:

1. **File này có vượt 300 dòng không?** → Nếu có khả năng, TÁCH ngay từ đầu
2. **Class/Composable này đã tồn tại chưa?** → Search codebase trước, REUSE nếu có
3. **Component này có thể reuse cho nơi khác không?** → Nếu có, đặt vào `core/ui/` hoặc shared module
4. **Logic này thuộc layer nào?** → UI / Domain / Data — KHÔNG được trộn layers
5. **Có class/hàm nào đang lặp logic tương tự không?** → Nếu có, REFACTOR thành shared component

## Hard Constraints (Vùng Cấm)

### 🚫 NO GOD CLASSES

| Indicator | Threshold | Action |
|-----------|-----------|--------|
| Public methods | > 10 methods | 🔴 **REFACTOR** |
| Lines of logic | > 200 lines | 🔴 **REFACTOR** |
| Mixed concerns | Logic + UI + DB | 🔴 **TÁCH NGAY** |

### 🚫 NO GOD FILES

| Rule | Limit |
|------|-------|
| **File size** | ≤ 300 dòng (tối đa 500) |
| **Classes per file** | 1 Class chính duy nhất |

### 🚫 NO LOGIC LEAKAGE

| Violation | Clean (mặc định) | Legacy-compatible |
|-----------|------------------|-------------------|
| Business Logic trong Composable/Activity | ➜ Move to `UseCase` / `Service` | ➜ Move to `ViewModel` / `Service` |
| SQL/Query trong ViewModel | ➜ Move to `Repository` | ➜ Move to data layer hiện hữu (`Repository` / `Dao` / `DataSource`) |
| API calls trong UI | ➜ Move to `DataSource` | ➜ Move to `ViewModel` / `Repository` theo project |

## Nguyên tắc cứng

| ❌ Sai | ✅ Đúng |
|--------|---------|
| Tạo `UserCard` mới khi đã có `ProfileCard` tương tự | Mở rộng `ProfileCard` hoặc extract shared `BaseCard` |
| Screen 500+ dòng | Tách thành `HeaderSection`, `ContentBody`, `ActionBar` |
| 3 screens cùng copy-paste search bar | Tạo `SearchableScaffold` composable dùng chung |
| Hardcode colors, padding, font sizes | Dùng `MaterialTheme`, design tokens, constants |
| Business logic trong `@Composable` | Tách vào UseCase/Service (Clean) hoặc ViewModel (legacy) |

> 🔴 **REUSE > CREATE.** Không bao giờ tạo file mới mà không kiểm tra codebase hiện tại trước.

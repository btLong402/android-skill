---
description: Đảm bảo tính nhất quán (Consistency) của UI, Design Tokens, Component Patterns
globs: "**/*.kt"
---

# Rule: App Consistency

> Kích hoạt: Khi tạo UI, thêm screen, hoặc chỉnh sửa composable

## Nguyên tắc: Mọi thứ phải nhất quán

**TRƯỚC KHI viết UI code**, bạn PHẢI kiểm tra các pattern hiện có trong project để đảm bảo consistency.

## 1. Design Tokens — Dùng chung, không hardcode

| ❌ Sai | ✅ Đúng |
|--------|---------|
| `Color(0xFF1A73E8)` | `MaterialTheme.colorScheme.primary` |
| `Modifier.padding(16.dp)` | `Modifier.padding(AppSpacing.md)` hoặc constant |
| `TextStyle(fontSize = 14.sp)` | `MaterialTheme.typography.bodyMedium` |
| `RoundedCornerShape(8.dp)` | `RoundedCornerShape(AppRadius.sm)` |

## 2. Component Patterns — Copy style từ existing screens

**TRƯỚC KHI tạo screen mới:**

1. Tìm screen tương tự trong codebase (list, detail, form, dashboard)
2. Sao chép cấu trúc, spacing, và layout pattern
3. Dùng cùng composable wrappers (Scaffold, TopAppBar style, padding)

| Element | Quy tắc |
|---------|---------|
| **TopAppBar** | Dùng chung 1 style/component cho toàn app |
| **Empty States** | Dùng chung composable, không tạo mới mỗi screen |
| **Loading States** | Dùng chung shimmer/skeleton, không mỗi chỗ 1 kiểu |
| **Error States** | Dùng chung error composable với retry action |
| **List Items** | Cùng padding, divider style, tap behavior |
| **Forms** | Cùng validation style, field spacing, button placement |
| **Dialogs** | Cùng shape, padding, button alignment |

## 3. Navigation & Transitions

- Dùng chung transition animations (không mỗi screen 1 kiểu)
- Consistent back button behavior
- Cùng pattern cho bottom sheets, modals, popups

## 4. Spacing System

Định nghĩa và tuân thủ spacing scale:

```kotlin
// ✅ Dùng constants
object AppSpacing {
    val xs = 4.dp
    val sm = 8.dp
    val md = 16.dp
    val lg = 24.dp
    val xl = 32.dp
}
```

> 🔴 **Khi có nghi ngờ:** Mở screen hiện tại có cùng chức năng → copy exact spacing và layout pattern. **Không sáng tạo riêng.**

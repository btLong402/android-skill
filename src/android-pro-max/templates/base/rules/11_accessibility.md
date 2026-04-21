---
description: Đảm bảo Android UIs accessible cho TalkBack, touch targets, contrast
globs: "**/*.kt"
---

# Rule: Accessibility

> Kích hoạt: Khi tạo hoặc chỉnh sửa UI composables

## Nguyên tắc: Accessibility là requirement, không phải optional

### Bắt buộc

| Quy tắc | Chi tiết |
|---------|----------|
| **Content Description** | Mọi interactive element và image phải có `contentDescription` |
| **Touch Target** | Tối thiểu 48dp x 48dp cho tất cả interactive elements |
| **Contrast** | Text-to-background contrast ratio >= 4.5:1 (WCAG AA) |
| **Font Scaling** | UI phải hoạt động khi user tăng font size lên 200% |
| **Focus Order** | Tab/focus order phải logic và tuần tự |
| **Headings** | Dùng `semantics { heading() }` cho section headings |

### Code Examples

```kotlin
// ✅ Image with content description
Image(
    painter = painterResource(R.drawable.profile),
    contentDescription = "User profile picture"
)

// ✅ Decorative image (no announcement)
Image(
    painter = painterResource(R.drawable.bg),
    contentDescription = null // Decorative
)

// ✅ Minimum touch target
IconButton(
    onClick = { /* action */ },
    modifier = Modifier.size(48.dp) // Minimum 48dp
) {
    Icon(Icons.Default.Close, contentDescription = "Close")
}

// ✅ Custom semantics
Text(
    text = "Settings",
    modifier = Modifier.semantics { heading() }
)
```

### Checklist

- [ ] Mọi `Icon` và `Image` có `contentDescription` hoặc explicitly null
- [ ] Tất cả buttons, toggles >= 48dp touch target
- [ ] Colors pass WCAG AA contrast (4.5:1 text, 3:1 large text)
- [ ] App responsive với font scaling (không bị cắt/overflow)
- [ ] TalkBack đọc đúng thứ tự và mô tả

> 🔴 **App không accessible = app không hoàn thành.** Test với TalkBack bật trước khi ship.

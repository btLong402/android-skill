---
description: Tự động sử dụng skill search trước khi viết code Android/Kotlin
globs: "**/*.kt"
---

# Rule: Tự động sử dụng Skill

> Kích hoạt: Khi làm việc với Android/Kotlin files

**TRƯỚC KHI viết code Android**, bạn PHẢI tự động sử dụng skill để lấy knowledge phù hợp. Không được bỏ qua bước này.

| Tình huống | Domains cần search |
|------------|-------------------|
| Tạo UI/Screen mới | `view`, `pattern`, `color`, `typography`, `landing` |
| Chọn package/thư viện | `package` (kèm `--stack` filter nếu có) |
| Thiết kế kiến trúc | `architect`, `pattern` |
| Tối ưu performance | `performance` |
| Accessibility | `accessibility` |
| Không chắc UI style | Dùng `--design-system` để generate design system |

**Workflow bắt buộc:**

```
User request → Xác định task type (Greenfield/Brownfield) theo Architecture Decision Matrix → Search skill (≥2 domains) → Đọc kết quả → Áp dụng vào code
```

> Tham chiếu: `19_architecture_decision_matrix.md` để chọn architecture strategy, state strategy, và refactor scope trước khi implement.

> ⚠️ Viết code Android mà không tham khảo skill trước = thiếu context = code chất lượng thấp.

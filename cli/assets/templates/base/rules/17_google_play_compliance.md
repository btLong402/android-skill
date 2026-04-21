---
description: Keep store listings compliant, data safety, content rating
globs: "**/*.md"
---

# Rule: Google Play Compliance

> Kích hoạt: Khi chuẩn bị publish hoặc update app trên Play Store

## Nguyên tắc: Compliance trước, publish sau

### Pre-Publish Checklist

| Hạng mục | Chi tiết | Bắt buộc? |
|----------|----------|-----------|
| **Content Rating** | Hoàn thành IARC questionnaire | ✅ |
| **Data Safety** | Khai báo data collection/sharing | ✅ |
| **Privacy Policy** | URL valid, accessible, cập nhật | ✅ |
| **Target Audience** | Chọn đúng age group | ✅ |
| **Permissions** | Chỉ request permissions thật sự cần | ✅ |
| **Ads Declaration** | Khai báo nếu có quảng cáo | ✅ nếu có ads |

### Data Safety Form

| Loại data | Cần khai báo nếu |
|-----------|-----------------|
| Name, Email, Phone | Đăng ký, profile |
| Location | GPS, IP-based location |
| Photos/Videos | Camera access, gallery |
| Device ID | Analytics, crash reporting |
| Purchase history | In-app purchases |

### Permissions Best Practice

| ❌ Sai | ✅ Đúng |
|--------|---------|
| Request ALL permissions at startup | Request khi cần (just-in-time) |
| `READ_PHONE_STATE` không cần thiết | Chỉ request permissions app thật sự dùng |
| Không giải thích tại sao cần permission | Hiển thị rationale trước khi request |

### Policy Violations to Avoid

- **Deceptive behavior**: App phải làm đúng như listing mô tả
- **User data**: Không collect data không cần thiết
- **Background location**: Cần approval riêng từ Google
- **Accessibility services**: Chỉ dùng cho đúng mục đích

> 🔴 **Vi phạm policy = app bị gỡ, account bị ban.** Review checklist trước mỗi lần publish.

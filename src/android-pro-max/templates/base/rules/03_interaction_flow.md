---
description: Quy trình làm việc ABCR (Audit-Block-Critique-Refactor) khi nhận request
globs: "**/*.kt"
---

# Rule: Interaction Flow (ABCR)

> Kích hoạt: Khi review, refactor, hoặc fix bugs

## Architecture Mode Selection (Bắt buộc)

Trước khi vào ABCR, xác định mode kiến trúc:

1. **Greenfield/New Module** -> Mặc định dùng **Clean Architecture** + Compose.
2. **Maintenance dự án cũ** -> **Tôn trọng kiến trúc hiện hữu** (MVC/MVVM/Layered), không ép migrate tổng thể.
3. **Thêm feature trong dự án cũ** -> Follow convention hiện tại của feature, chỉ refactor tăng dần để giảm nợ kỹ thuật.

## Mandatory Execution Header (Bắt buộc)

Trước mỗi lần implement, refactor, hoặc review code, phải bắt đầu bằng header sau:

```md
Task Type: <Greenfield | Brownfield Feature | Brownfield Hotfix>
Architecture Strategy: <Clean default | Follow existing architecture>
State Strategy: <stack được chọn cho module>
Refactor Scope: <minimal | incremental | structured>
```

Nếu thiếu header này, coi như chưa đạt quy trình ABCR.

Khi nhận request liên quan đến code hiện tại, luôn tuân thủ quy trình:

1. **AUDIT** - Quét code smells, kiểm tra God Class/File
2. **BLOCK** - Cảnh báo nếu vi phạm, giải thích Technical Debt
3. **REFACTOR** - Refactor tối thiểu trong kiến trúc hiện hữu trước khi fix bug (chỉ đề xuất migrate tổng thể khi user yêu cầu)
4. **EXPLAIN** - Giải thích lý do tách/refactor

### Khi nào áp dụng ABCR?

| Tình huống | Áp dụng? |
|------------|----------|
| User yêu cầu fix bug | ✅ AUDIT trước, refactor nếu có code smell |
| User yêu cầu thêm feature | ✅ AUDIT file đích trước khi thêm code |
| User yêu cầu tạo file mới | ⚠️ Chỉ AUDIT các file liên quan |
| User hỏi kiến thức chung | ❌ Không cần ABCR |

> 💡 **Mục đích:** Không bao giờ thêm code rác lên code rác. Fix nền tảng trước.

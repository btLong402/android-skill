---
description: Tối ưu hiệu năng, recomposition, LazyColumn, coroutine, memory
globs: "**/*.kt"
---

# Rule: Performance

> Kích hoạt: Khi viết composable, xử lý danh sách, hoặc coroutine operations

## Nguyên tắc: Performance là requirement, không phải nice-to-have

### Compose Recomposition

| ❌ Sai | ✅ Đúng | Impact |
|--------|---------|--------|
| Unstable parameters trong composable | `@Stable` hoặc `@Immutable` annotations | Giảm recomposition |
| `List<T>` parameters | `ImmutableList<T>` hoặc `PersistentList<T>` | Prevent unnecessary recomposition |
| Lambda captures mutable state | Extract và hoist callbacks | Tránh tạo lambda mỗi recomposition |
| Inline function trong `@Composable` | Extract method hoặc `remember` | Tránh tạo closure mỗi frame |
| Rebuild toàn tree | Scoped state với `derivedStateOf` | Chỉ rebuild phần thay đổi |

### Async & Coroutine

| Quy tắc | Lý do |
|----------|-------|
| KHÔNG gọi suspend function trong `@Composable` trực tiếp | Block UI thread |
| Heavy JSON parsing → dùng `withContext(Dispatchers.Default)` | Chạy trên background thread |
| Image loading → dùng `Coil` hoặc `Glide` | Tránh OOM, tự cache |
| Debounce search input (300-500ms) | Giảm API calls |
| Structured concurrency → dùng `viewModelScope` | Tự cancel khi ViewModel cleared |

### State Management Performance

```kotlin
// ❌ Toàn composable tree recompose
var counter by remember { mutableStateOf(0) }

// ✅ Scoped recomposition
val counter = remember { mutableIntStateOf(0) }
// Chỉ Text recompose
Text("${counter.intValue}")
```

### Performance (Bài toán Scale)

Code chạy mượt ở 10 items có thể crash app ở 10,000 items. ANR và OOM thường âm thầm và khó debug.

| Quy mô | Giải pháp Render |
|--------|------------------|
| Ít items (< 20) | `Column` bọc trong `verticalScroll` (Có thể chấp nhận) |
| Nhiều items (Hàng ngàn) | **BẮT BUỘC** dùng `LazyColumn` kết hợp Pagination |
| Grid dữ liệu lớn | `LazyVerticalGrid` hoặc Paging 3 |

### Checklist trước ship

- [ ] Tất cả composable parameters stable/immutable
- [ ] LazyColumn/LazyRow dùng `key` parameter
- [ ] Màn hình danh sách có hỗ trợ phân trang (Paging) nếu data có thể phình to
- [ ] Không có `Log.d()` còn sót (dùng `Timber` hoặc ProGuard strip)
- [ ] Baseline Profile đã generate cho critical user journeys

> 🔴 **Nếu list > 20 items → BẮT BUỘC dùng `LazyColumn`.** Luôn tự hỏi: *"Nếu user có 1 triệu record thì sao?"*

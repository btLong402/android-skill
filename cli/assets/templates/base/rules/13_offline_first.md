---
description: Ưu tiên offline-first experiences với Room, DataStore, cache strategy
globs: "**/*.kt"
---

# Rule: Offline-First

> Kích hoạt: Khi thiết kế data flow cho user-facing features

## Nguyên tắc: Local trước, Remote sau

### Strategy

| Bước | Hành động |
|------|-----------|
| 1 | Đọc data từ local cache (Room/DataStore) → hiển thị ngay |
| 2 | Gọi API remote → cập nhật local cache |
| 3 | Emit data mới từ local cache → UI tự update |
| 4 | Nếu mất mạng → hiển thị data cũ + indicator offline |

### Pattern chuẩn

```kotlin
// ✅ Repository: local-first with remote refresh
class UserRepository(
    private val localSource: UserDao,
    private val remoteSource: UserApi,
) {
    fun getUsers(): Flow<List<User>> = flow {
        // 1. Emit cached data first
        val cached = localSource.getAll()
        emit(cached.map { it.toEntity() })

        // 2. Fetch remote and update cache
        try {
            val remote = remoteSource.getUsers()
            localSource.insertAll(remote.map { it.toLocal() })
        } catch (e: Exception) {
            if (e is CancellationException) throw e
            // Silent fail: user already has cached data
            Log.w("UserRepo", "Remote fetch failed", e)
        }

        // 3. Emit updated data from cache
        emitAll(localSource.observeAll().map { list ->
            list.map { it.toEntity() }
        })
    }
}
```

### Sync Status

| Status | Hiển thị |
|--------|----------|
| `SYNCED` | Data mới nhất, no indicator |
| `PENDING` | Badge hoặc icon "đang đồng bộ" |
| `OFFLINE` | Banner "Đang offline, hiển thị data cũ" |
| `ERROR` | Error message + retry button |

> 🔴 **Không chặn user khi mất mạng.** Hiển thị data cached + offline indicator.

---
description: Viết Unit Test, UI Test, Integration Test cho Android
globs: "**/*.kt"
---

# Rule: Testing

> Kích hoạt: Khi tạo feature mới, fix bug, hoặc refactor logic

## Nguyên tắc: Không có test = Không hoàn thành

### Khi nào PHẢI viết test

| Loại code | Test bắt buộc | Ví dụ |
|-----------|---------------|-------|
| Business logic | Unit test | UseCase, Service, Validator |
| Repository/DataSource | Unit test với mock | API calls, Room queries |
| ViewModel | Unit test với Turbine | StateFlow assertions |
| Composable có logic | UI test | Form validation, state changes |
| User flow quan trọng | Integration test | Login, checkout, onboarding |

### Khi nào KHÔNG cần test

- Pure UI composable không có logic (chỉ layout/styling)
- Generated code (Room DAOs, Moshi adapters)
- Constants, enums đơn giản

### Pattern chuẩn

```kotlin
// ✅ Test structure: Arrange → Act → Assert
@Test
fun `should return user when API succeeds`() = runTest {
    // Arrange
    coEvery { mockApi.getUser("123") } returns UserDto(name = "John")

    // Act
    val result = useCase.execute("123")

    // Assert
    assertThat(result).isInstanceOf(Result.Success::class.java)
    assertThat((result as Result.Success).data.name).isEqualTo("John")
}
```

### Quy tắc

- File test đặt cùng tên: `UserService.kt` → `UserServiceTest.kt`
- Dùng `mockk` hoặc `Mockito-Kotlin` cho mocking
- Dùng `kotlinx.coroutines.test` cho coroutine testing
- Dùng `app.cash.turbine` cho Flow testing
- Mỗi test case chỉ test 1 behavior
- Tên test mô tả behavior: `` `should [expected] when [condition]` ``

> 🔴 **Fix bug?** Viết test reproduce bug TRƯỚC, rồi mới fix.

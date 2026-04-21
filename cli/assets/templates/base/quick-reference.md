
## Quick Reference

### AI Tools Commands

```bash
# Format code (ALWAYS run after changes)
ktlint -F

# Static analysis
./gradlew detekt

# Android linting
./gradlew lint

# Run unit tests
./gradlew test

# Run connected tests
./gradlew connectedDebugAndroidTest

# Build debug APK
./gradlew assembleDebug

# Clean build
./gradlew clean
```

### Search Commands

```bash
# Auto-detect domain
python3 {{SCRIPT_PATH}}/search.py "LazyColumn" --top 5

# Specific domain
python3 {{SCRIPT_PATH}}/search.py "network http" --domain package --top 5

# Stack filter (compose, xml, hilt, koin)
python3 {{SCRIPT_PATH}}/search.py "state" --stack compose --top 5

# JSON output
python3 {{SCRIPT_PATH}}/search.py "login" --json --top 3

# Google Play Console workflow
python3 {{SCRIPT_PATH}}/search.py "google play listing" --domain play-store --top 5
python3 {{SCRIPT_PATH}}/search.py "data safety content rating" --domain play-store --json --top 5
```

### Package Management

```bash
# Add dependency (build.gradle.kts)
implementation("group:artifact:version")

# Add KSP dependency
ksp("group:artifact:version")

# Refresh dependencies
./gradlew --refresh-dependencies

# Show dependency tree
./gradlew dependencies
./gradlew :app:dependencyInsight --dependency kotlinx-coroutines-core
```

### Example Workflow

**User Request:** "Tạo màn hình đăng nhập"

1. **Search views:**
   ```bash
   python3 {{SCRIPT_PATH}}/search.py "form input" --domain view --top 5
   ```

2. **Search patterns:**
   ```bash
   python3 {{SCRIPT_PATH}}/search.py "authentication login" --domain pattern --top 5
   ```

3. **Search packages:**
   ```bash
   python3 {{SCRIPT_PATH}}/search.py "validation" --domain package --top 5
   ```

4. **Apply results** với native state management (ViewModel + StateFlow)

### Google Play Console Workflow

1. Search `play-store` for ASO, listing copy, and compliance guidance.
2. Generate text assets with the correct limits before writing anything final.
3. Validate content rating, data safety, screenshots, and privacy policy details.
4. Export Markdown for humans and JSON for machine-readable handoff.

5. **Validate:**
   ```bash
   ktlint -F && ./gradlew lint && ./gradlew test
   ```

### Quick Code Templates

```kotlin
// Structured Logging (use instead of println)
import android.util.Log
Log.d("App.Module", "Message")

// Sealed UI State
sealed interface UiState<out T> {
    data object Loading : UiState<Nothing>
    data class Success<T>(val data: T) : UiState<T>
    data class Error(val message: String) : UiState<Nothing>
}

// ViewModel Pattern
class LoginViewModel(
    private val repository: AuthRepository,
) : ViewModel() {
    private val _uiState = MutableStateFlow(LoginUiState())
    val uiState: StateFlow<LoginUiState> = _uiState.asStateFlow()

    fun onEmailChanged(value: String) {
        _uiState.update { it.copy(email = value) }
    }
}

// Compose Navigation
val navController = rememberNavController()
NavHost(navController, startDestination = "home") {
    composable("home") { HomeScreen() }
    composable("profile/{userId}") { backStackEntry ->
        ProfileScreen(userId = backStackEntry.arguments?.getString("userId"))
    }
}
```

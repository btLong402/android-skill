# {{TITLE}}

{{DESCRIPTION}}

---

## Prerequisites

```bash
python3 --version || python --version
```

---

## How to Use This {{SKILL_OR_WORKFLOW}}

### Step 1: Analyze User Requirements

Trích xuất thông tin từ request:
- **Language**: Kotlin first, idiomatic null-safety, data classes, sealed classes, extension functions
- **Architecture**: Clean Architecture, Feature-First, modularization
- **UI Stack**: Jetpack Compose, Material 3, adaptive layouts
- **State**: ViewModel, StateFlow, MutableState, LiveData only if needed

### Step 2: Search Relevant Data

```bash
python3 {{SCRIPT_PATH}}/search.py "<keyword>" --top 5
```

**Với domain cụ thể:**
```bash
python3 {{SCRIPT_PATH}}/search.py "<keyword>" --domain view --top 5
python3 {{SCRIPT_PATH}}/search.py "<keyword>" --domain package --top 5
```

**Với stack filter:**
```bash
python3 {{SCRIPT_PATH}}/search.py "<keyword>" --stack compose --top 5
```

**JSON output:**
```bash
python3 {{SCRIPT_PATH}}/search.py "<keyword>" --json --top 5
```

**Available domains (18):** `view`, `package`, `pattern`, `architect`, `chart`, `color`, `typography`, `style`, `ux`, `icon`, `landing`, `naming`, `product`, `prompt`, `play-store`, `performance`, `ui-reasoning`, `accessibility`

**Available stacks:** `compose`, `xml`, `hilt`, `koin`

### Step 3: Apply Results

Áp dụng kết quả search vào code theo các Agent Rules đã cài đặt.

---

## Search Reference

| Domain | File | Content |
|--------|------|---------|
| Views | `view.csv` | 65+ Compose/View components |
| Packages | `package.csv` | 100+ Kotlin/Android libraries |
| Patterns | `pattern.csv` | 100+ design patterns |
| Architecture | `architect.csv` | Clean Architecture layers |
| Performance | `performance.csv` | 35+ performance patterns |
| Accessibility | `accessibility.csv` | 35+ accessibility patterns |
| UI Reasoning | `ui-reasoning.csv` | 35+ UI decision rules |
| Charts | `chart.csv` | Chart recommendations |
| Colors | `color.csv` | Color palettes |
| Typography | `typography.csv` | Font pairings |
| Styles | `style.csv` | UI style guidelines |
| UX Guidelines | `ux.csv` | UX best practices |
| Icons | `icon.csv` | Icon recommendations |
| Landing | `landing.csv` | Landing/onboarding patterns |
| Naming | `naming.csv` | Kotlin/Android naming conventions |
| Products | `product.csv` | Product type styling |
| Prompts | `prompt.csv` | AI prompt templates |
| Play Store | `play-store.csv` | ASO, store listing, compliance, privacy |

---

## Google Play Console Workflow

Use the `play-store` domain when the user asks for ASO, app listing copy, content rating, data safety, screenshots, privacy policy, or Play Console export.

### Suggested Flow

1. Analyze the app input and extract USP, persona, keywords, category, and tags.
2. Generate store text assets with strict length limits.
3. Validate compliance details for content rating, data safety, and privacy.
4. Produce screenshot and feature graphic guidance.
5. Export the result as Markdown and JSON when needed.

### Example Queries

```bash
python3 {{SCRIPT_PATH}}/search.py "google play store listing" --domain play-store --top 5
python3 {{SCRIPT_PATH}}/search.py "content rating data safety" --domain play-store --top 5
python3 {{SCRIPT_PATH}}/search.py "app name short description" --domain play-store --json --top 5
```

### Output Targets

- App Name: max 30 characters, brand + core keyword
- Short Description: max 80 characters, concise value proposition
- Full Description: max 4000 characters, structured and policy-safe
- Compliance Pack: content rating answers, data safety table, privacy notes
- Visual Pack: first screenshot guidance, feature graphic, icon rules

## Example Workflow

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

4. **Apply results** theo Agent Rules (consistency, error handling, testing...)

5. **Validate:**
   ```bash
   ktlint -F && ./gradlew lint && ./gradlew test
   ```
{{QUICK_REFERENCE}}

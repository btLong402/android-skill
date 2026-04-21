# ⚡ Android Pro Max

**Expert architectural intelligence for building robust, scalable, modern Android applications.**

[![Android](https://img.shields.io/badge/Android-3DDC84?logo=android&logoColor=white)](https://developer.android.com)
[![Kotlin](https://img.shields.io/badge/Kotlin-7F52FF?logo=kotlin&logoColor=white)](https://kotlinlang.org)
[![Jetpack Compose](https://img.shields.io/badge/Jetpack_Compose-4285F4?logo=jetpackcompose&logoColor=white)](https://developer.android.com/jetpack/compose)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

[Overview](#-overview) | [Features](#-features) | [Installation](#-installation) | [Usage](#-usage) | [Supported Assistants](#-supported-ai-assistants)

---

## 🌟 Overview

**Android Pro Max** là một lớp AI Intelligence chuyên sâu dành cho phát triển Android hiện đại, tập trung vào Kotlin, Jetpack Compose, Clean Architecture, MVI/MVVM, Coroutines, Flow, Room, WorkManager, Hilt, KSP, Gradle, và tiêu chuẩn Play Store.

Mục tiêu của skill này là giúp AI coding assistant đưa ra khuyến nghị thực tế, bền vững, và phù hợp với hệ sinh thái Kotlin/Android hiện tại. Skill này không chỉ gợi ý library hay pattern, mà còn định hướng cách ra quyết định kiến trúc, cách tổ chức module, cách quản lý state, và cách thiết kế trải nghiệm Android đúng chuẩn.

---

## 🧠 Architecture: Rules (Brain) + Skill (Hands)

Android Pro Max tách biệt rõ ràng **logic ra quyết định** và **công cụ thực thi**:

| Layer | Vai trò | Nội dung |
|-------|---------|----------|
| **🧠 Rules (Brain)** | System prompt, persona, constraints | 19 modular rule files - định nghĩa cách suy nghĩ, giới hạn an toàn, luồng quyết định |
| **🤲 Skill (Hands)** | Tools, search, data access | Search commands, domain data files, design system generator |

### 🧠 19 Modular Rules

**Tier 1: Foundation Rules (Bắt buộc)**
```
├── 01_skill_usage
├── 02_code_quality
├── 03_interaction_flow
├── 04_app_consistency
└── 05_error_handling
```

**Tier 2: Code Quality Rules**
```
├── 06_testing
├── 07_performance
├── 08_security
├── 09_state_management
└── 10_naming_conventions
```

**Tier 3: UX & Resilience Rules**
```
├── 11_accessibility
├── 12_network_resiliency
├── 13_offline_first
├── 14_ui_graceful_degradation
└── 15_state_lifecycle
```

**Tier 4: Play Store & Product Rules**
```
├── 16_google_play_aso
├── 17_google_play_compliance
├── 18_google_play_visuals
└── 19_architecture_decision_matrix
```

> 📖 Reference: [Android Developers](https://developer.android.com)

### Why this structure matters

- Rules quyết định cách AI suy nghĩ khi viết Kotlin/Android.
- Skill content cung cấp workflow cụ thể để tra cứu và áp dụng nhanh.
- Data files cho phép search theo domain thay vì trả lời cảm tính.
- Templates giúp thống nhất output giữa nhiều assistant khác nhau.

---

## 🚀 Features

- **Intelligent Design System Generator**: Gợi ý theme, typography, color system, spacing, và component patterns theo app category.
- **Architecture Guidance**: Clean Architecture, modularization, MVI/MVVM, repository pattern, use-cases, DI, and boundary mapping between data/domain/presentation.
- **Premium UI/UX Patterns**: Jetpack Compose patterns cho lists, forms, dashboards, onboarding, and empty states with state hoisting and recomposition safety.
- **Smart Dependency Selection**: Hướng dẫn chọn Android libraries phù hợp, tránh trùng stack và over-engineering, ưu tiên Kotlin-first libraries.
- **Performance Optimization**: Compose recomposition, list rendering, memory, concurrency, startup, and coroutine dispatching.
- **Accessibility**: Semantics, touch targets, contrast, font scaling, and screen reader support.
- **Android Reasoning**: App category decisions cho mobile patterns, navigation, and platform constraints.
- **Security & Integrity**: Secure storage, network handling, auth flows, and privacy-conscious defaults.
- **Play Store Readiness**: ASO, listing copy, compliance, data safety, and visual guidance.

---

## 📦 Installation

### The Quick Way

```bash
npx android-pro-max-cli
```

### Global Installation

```bash
npm install -g android-pro-max-cli
android-pro-max init
android-pro-max init --ai claude
android-pro-max init --ai cursor
android-pro-max init --ai copilot
```

### Other Commands

```bash
android-pro-max versions
android-pro-max update
android-pro-max update --ai claude
```

### Supported AI Assistants

| Assistant | Install Type | Structure | Rules File |
|-----------|--------------|-----------|------------|
| Claude Code | Full | `.claude/skills/android-pro-max/` | `CLAUDE.md` (append) |
| Codex | Full | `.codex/skills/android-pro-max/` | `.codex/rules/` |
| Continue | Full | `.continue/skills/android-pro-max/` | `.continue/rules/` |
| Gemini CLI | Full | `.gemini/skills/android-pro-max/` | `.gemini/rules/` |
| OpenCode | Full | `.opencode/skills/android-pro-max/` | `.opencode/rules/` |
| CodeBuddy | Full | `.codebuddy/skills/android-pro-max/` | `.codebuddy/rules/` |
| Trae | Full | `.trae/skills/android-pro-max/` | `.trae/rules/` |
| VS Code | Full | `.vscode/skills/android-pro-max/` | `.vscode/rules/` |
| Cursor | Reference | `.cursor/commands/` + `.shared/` | `.cursor/rules/` |
| Windsurf | Reference | `.windsurf/skills/` + `.shared/` | `.windsurf/rules/` |
| GitHub Copilot | Reference | `.github/prompts/` + `.shared/` | `copilot-instructions.md` |

**Install Types:**
- **Full**: Data và scripts nằm trong skill folder (standalone).
- **Reference**: Skill file trỏ đến `.shared/` folder chung.

---

## 🏗 Architecture

```
src/android-pro-max/
├── data/
│   ├── architect.csv
│   ├── package.csv
│   ├── pattern.csv
│   ├── performance.csv
│   ├── play-store.csv
│   └── ...
├── scripts/
│   ├── search.py
│   ├── core.py
│   └── design_system.py
└── templates/
	 ├── base/
	 │   ├── skill-content.md
	 │   ├── quick-reference.md
	 │   └── rules/
	 └── platforms/
```

The search engine uses domain-tagged CSV files to keep guidance practical and easy to extend. Domain auto-detection is available when `--domain` is omitted.

---

## 🔄 Sync Rules

**Source of Truth:** `src/android-pro-max/`

When modifying files:

1. **Data & Scripts** - Edit in `src/android-pro-max/`:
	- `data/*.csv`
	- `scripts/*.py`
	- Changes are consumed directly from source in this repo layout.

2. **Templates** - Edit in `src/android-pro-max/templates/`:
	- `base/skill-content.md`
	- `base/quick-reference.md`
	- `base/rules/*.md`
	- `platforms/*.json`

3. **CLI Assets** - When publishing:
	```bash
	cp -r src/android-pro-max/data/* cli/assets/data/
	cp -r src/android-pro-max/scripts/* cli/assets/scripts/
	cp -r src/android-pro-max/templates/* cli/assets/templates/
	```

4. **Reference Folders** - The CLI can generate assistant-specific folders from templates during installation.

---

## 📊 Data Sources

| Type | File | Content |
|------|------|---------|
| View | `view.csv` | Android UI components and usage guidance |
| Package | `package.csv` | Kotlin/Android libraries and pairings |
| Pattern | `pattern.csv` | Compose, MVVM, state, and UI patterns |
| Architecture | `architect.csv` | Clean Architecture and modular boundaries |
| Performance | `performance.csv` | Compose, coroutine, and runtime performance patterns |
| Accessibility | `accessibility.csv` | Semantics, touch targets, font scaling |
| UI Reasoning | `ui-reasoning.csv` | App category decisions and UI direction |
| Color | `color.csv` | Color palette guidance |
| Typography | `typography.csv` | Font pairing guidance |
| Style | `style.csv` | UI style recommendations |
| UX | `ux.csv` | UX best practices |
| Icon | `icon.csv` | Icon guidance |
| Landing | `landing.csv` | Onboarding and landing patterns |
| Naming | `naming.csv` | Kotlin and Android naming conventions |
| Product | `product.csv` | Product-specific UI considerations |
| Prompt | `prompt.csv` | Prompt templates for Android tasks |
| Play Store | `play-store.csv` | ASO, listing, compliance, and visual guidance |
| Charts | `chart.csv` | Chart recommendations for mobile dashboards |

---

## 🛠 Usage

### Skill Mode

```text
Tạo màn hình login với Kotlin, Clean Architecture, Hilt, ViewModel, StateFlow, và Jetpack Compose
```

### Search Script

```bash
python3 src/android-pro-max/scripts/search.py "compose lazy list" --top 5
python3 src/android-pro-max/scripts/search.py "navigation flow" --domain pattern --top 5
python3 src/android-pro-max/scripts/search.py "play store listing" --domain play-store --top 5
python3 src/android-pro-max/scripts/search.py "room datastore" --domain package --top 5
python3 src/android-pro-max/scripts/search.py "login screen" --json --top 5
```

### Google Play Console Workflow

1. Analyze the app and extract USP, audience, category, and keywords.
2. Search `play-store` for listing copy and compliance guidance.
3. Validate permissions, data safety, content rating, and privacy policy.
4. Produce screenshot story, feature graphic guidance, and icon direction.
5. Export output in Markdown or JSON depending on the handoff target.

### Validation

```bash
ktlint -F
./gradlew detekt
./gradlew lint
./gradlew test
./gradlew connectedDebugAndroidTest
```

---

## 📐 Technical Standards

- **Kotlin 2.x**: data class, sealed class, extension function, inline/value class when appropriate
- **Coroutines**: suspend, Flow, structured concurrency, Dispatcher control
- **UI**: Jetpack Compose, Material 3, Preview-friendly composables
- **State**: ViewModel, StateFlow, immutable UI state, state hoisting
- **Architecture**: Clean Architecture, Feature-First, repository/use-case boundaries
- **Data**: Room, DataStore, kotlinx.serialization, Moshi when necessary
- **DI**: Hilt or Koin only when justified by project constraints
- **Testing**: JUnit, kotlinx.coroutines.test, Turbine, Compose UI test
- **Logging**: structured logging; never silent failures
- **Naming**: Kotlin file names should match the primary type; avoid ambiguous abbreviations
- **Accessibility**: semantics, screen reader labels, 48dp targets, font scaling support

---

## 🔄 Interaction Flow

1. **AUDIT** - Xác định loại app, stack hiện có, và ràng buộc nền tảng.
2. **BLOCK** - Chỉ ra anti-pattern, migration risk, hoặc architecture smell.
3. **REFACTOR** - Đề xuất tách lớp, tách module, hoặc đổi state model.
4. **EXPLAIN** - Giải thích ngắn gọn vì sao cách đó phù hợp với Kotlin/Android.

---

## 📦 Example Workflows

**User Request:** "Tạo màn hình đăng nhập"

1. Search `pattern` cho authentication flow.
2. Search `package` cho Compose form, validation, và networking libs nếu cần.
3. Search `accessibility` cho semantics, focus order, and touch targets.
4. Search `architect` cho presentation/domain/data split.
5. Build with immutable `UiState`, `ViewModel`, and one-way data flow.

**User Request:** "Làm dashboard tài chính"

1. Search `ui-reasoning` cho fintech/dashboard guidance.
2. Search `chart` cho chart types phù hợp mobile.
3. Search `performance` cho lazy rendering và recomposition control.
4. Search `color` và `typography` cho trust-heavy visual language.

---

## 🤖 Supported Assistants Usage

- **Skill Mode**: Claude Code, Codex, Continue, Gemini CLI, OpenCode, CodeBuddy, Trae, VS Code.
- **Reference Mode**: Cursor, Windsurf, GitHub Copilot.

> Khi dùng Cursor/Windsurf/Copilot, skill content đóng vai trò reference; rules được generate theo platform format và sync từ templates.

---

## 📦 Installation

### The Quick Way

```bash
npx android-pro-max-cli
```

### Global Installation

```bash
npm install -g android-pro-max-cli
android-pro-max init
android-pro-max init --ai claude
android-pro-max init --ai cursor
```

### Other Commands

```bash
android-pro-max versions
android-pro-max update
```

---

## 🤖 Supported AI Assistants

| Assistant | Install Type | Structure | Rules File |
|-----------|--------------|-----------|------------|
| Claude Code | Full | `.claude/skills/android-pro-max/` | `CLAUDE.md` (append) |
| Codex | Full | `.codex/skills/android-pro-max/` | `.codex/rules/` |
| Continue | Full | `.continue/skills/android-pro-max/` | `.continue/rules/` |
| Gemini CLI | Full | `.gemini/skills/android-pro-max/` | `.gemini/rules/` |
| OpenCode | Full | `.opencode/skills/android-pro-max/` | `.opencode/rules/` |
| CodeBuddy | Full | `.codebuddy/skills/android-pro-max/` | `.codebuddy/rules/` |
| Trae | Full | `.trae/skills/android-pro-max/` | `.trae/rules/` |
| VS Code | Full | `.vscode/skills/android-pro-max/` | `.vscode/rules/` |
| Cursor | Reference | `.cursor/commands/` + `.shared/` | `.cursor/rules/` |
| Windsurf | Reference | `.windsurf/skills/` + `.shared/` | `.windsurf/rules/` |
| GitHub Copilot | Reference | `.github/prompts/` + `.shared/` | `copilot-instructions.md` |

---

## 🔄 Sync Rules

**Source of Truth:** `src/android-pro-max/`

Khi chỉnh sửa data, scripts, hoặc templates, hãy đồng bộ chúng sang CLI assets trước khi phát hành.

```bash
cp -r src/android-pro-max/data/* cli/assets/data/
cp -r src/android-pro-max/scripts/* cli/assets/scripts/
cp -r src/android-pro-max/templates/* cli/assets/templates/
```

---

## 🛠 Usage

### Skill Mode

```
Tạo màn hình login với Kotlin, Clean Architecture, Hilt, ViewModel, StateFlow, và Jetpack Compose
```

### Search Script

```bash
python3 src/android-pro-max/scripts/search.py "compose lazy list" --top 5
python3 src/android-pro-max/scripts/search.py "navigation flow" --domain pattern --top 5
python3 src/android-pro-max/scripts/search.py "play store listing" --domain play-store --top 5
```

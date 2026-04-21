---
description: Chọn architecture path đúng cho new hoặc existing Android apps
globs: "**/*.kt"
---

# Rule: Architecture Decision Matrix

> Kích hoạt: Trước khi bắt đầu implement bất kỳ feature nào

So sánh greenfield và brownfield trước khi chọn stack, module boundaries, và migration strategy. Chọn giữa Compose-only, hybrid View/Compose, hay legacy XML theo bối cảnh thật.

## Decision Matrix

| Context | Recommended Direction | Why |
|---------|----------------------|-----|
| Greenfield, small team, modern target SDK | Compose-first, ViewModel + StateFlow | Fast feedback loop, less legacy overhead, simpler UI state |
| Greenfield, enterprise scale | Modular Compose-first with feature boundaries | Easier ownership, testability, and parallel development |
| Brownfield, large XML surface | Hybrid View/Compose migration | Reduce risk while introducing Compose gradually |
| Brownfield, technical debt in presentation layer | Extract ViewModel/domain first, then migrate UI | Stabilize behavior before changing framework surface |
| App with heavy form flow and legacy widgets | Keep XML where stable, isolate new surfaces in Compose | Avoid rewrite cost when UI is already working |
| App with simple screens and high iteration pace | Compose-only | Lower ceremony and better preview/test workflow |

## State Strategy Matrix

| Context | State Tool | Reasoning |
|---------|-----------|-----------|
| New feature, simple state | `remember` + `mutableStateOf` | Lightweight, local |
| New feature, complex state | ViewModel + StateFlow | Survives config changes |
| Legacy module with LiveData | Keep LiveData | Avoid migration cost |
| Cross-screen shared state | Shared ViewModel / Navigation args | Scoped to navigation graph |
| App-wide state (auth, theme) | DataStore / Repository singleton | Single source of truth |

## Refactor Scope Matrix

| Task Type | Scope | Example |
|-----------|-------|---------|
| Greenfield feature | `structured` | Full Clean Architecture layers |
| Brownfield new screen | `incremental` | Follow existing patterns, improve locally |
| Brownfield hotfix | `minimal` | Fix + unit test only, no architecture changes |
| Tech debt sprint | `structured` | Planned migration with test coverage |

## Architecture Signals

- Choose **Compose-only** when the product is still early, the team knows Compose, and there is no major legacy UI constraint.
- Choose **hybrid** when migration needs to happen incrementally or when a design system must coexist with old screens.
- Choose **XML-first** only when the codebase is deeply legacy and migration cost is not justified yet.

## Kotlin Boundaries

- Presentation: immutable UiState, intent handlers, and navigation events.
- Domain: use cases, business rules, and platform-agnostic models.
- Data: DTOs, mappers, repositories, and data sources.
- Cross-cutting: logging, dispatchers, serializers, and error mapping.

## Migration Strategy

1. Stabilize state model before moving UI.
2. Introduce ViewModel boundaries.
3. Extract reusable composables or XML fragments by feature.
4. Move shared logic into domain/use-case layer.
5. Measure behavior after each migration slice.

> 🔴 **Luôn xác định Task Type + Architecture Strategy + State Strategy + Refactor Scope TRƯỚC khi code.** Tham chiếu rule `03_interaction_flow.md` cho Mandatory Execution Header.

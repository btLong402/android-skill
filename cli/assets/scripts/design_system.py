#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Android Pro Max Design System Generator - Aggregates search results and applies reasoning
to generate comprehensive design system recommendations for Android/Kotlin apps.

Usage:
    from design_system import generate_design_system
    result = generate_design_system("fintech banking app", "MyApp")

    # With persistence (Master + Overrides pattern)
    result = generate_design_system("fintech banking app", "MyApp", persist=True)
    result = generate_design_system("fintech banking app", "MyApp", persist=True, page="dashboard")
"""

from __future__ import annotations

import csv
import json
from datetime import datetime
from pathlib import Path
from typing import Any
from core import search, DATA_DIR


# ============ CONFIGURATION ============
REASONING_FILE = "ui-reasoning.csv"

SEARCH_CONFIG = {
    "product": {"max_results": 1},
    "style": {"max_results": 3},
    "color": {"max_results": 2},
    "typography": {"max_results": 2},
    "pattern": {"max_results": 3},
    "architect": {"max_results": 2},
    "landing": {"max_results": 2}
}


# ============ DESIGN SYSTEM GENERATOR ============
class DesignSystemGenerator:
    """Generates design system recommendations from aggregated searches."""

    def __init__(self) -> None:
        self.reasoning_data: list[dict[str, str]] = self._load_reasoning()

    def _load_reasoning(self) -> list[dict[str, str]]:
        """Load reasoning rules from CSV."""
        filepath = DATA_DIR / REASONING_FILE
        if not filepath.exists():
            return []
        with open(filepath, 'r', encoding='utf-8') as f:
            return list(csv.DictReader(f))

    def _multi_domain_search(self, query: str, style_priority: list[str] | None = None) -> dict[str, Any]:
        """Execute searches across multiple domains."""
        results: dict[str, Any] = {}
        for domain, config in SEARCH_CONFIG.items():
            if domain == "style" and style_priority:
                priority_query = " ".join(style_priority[:2]) if style_priority else query
                combined_query = f"{query} {priority_query}"
                results[domain] = search(combined_query, domain, config["max_results"])
            else:
                results[domain] = search(query, domain, config["max_results"])
        return results

    def _find_reasoning_rule(self, category: str) -> dict[str, str]:
        """Find matching reasoning rule for a category."""
        category_lower = category.lower()

        for rule in self.reasoning_data:
            if rule.get("App_Category", "").lower() == category_lower:
                return rule

        for rule in self.reasoning_data:
            app_cat = rule.get("App_Category", "").lower()
            if app_cat in category_lower or category_lower in app_cat:
                return rule

        for rule in self.reasoning_data:
            app_cat = rule.get("App_Category", "").lower()
            keywords = app_cat.replace("/", " ").replace("-", " ").split()
            if any(kw in category_lower for kw in keywords):
                return rule

        return {}

    def _apply_reasoning(self, category: str, search_results: dict[str, Any]) -> dict[str, Any]:
        """Apply reasoning rules to search results with intelligent decision processing."""
        rule = self._find_reasoning_rule(category)

        if not rule:
            return {
                "pattern": "Clean Architecture + Feature-First",
                "style_priority": ["Material 3", "Minimalism"],
                "color_mood": "Professional",
                "typography_mood": "Clean",
                "key_effects": "Subtle animations, smooth transitions",
                "anti_patterns": "",
                "decision_rules": {},
                "severity": "MEDIUM",
                "must_have_features": [],
                "conversion_focus": ""
            }

        decision_rules: dict[str, Any] = {}
        must_have_features: list[Any] = []
        try:
            decision_rules = json.loads(str(rule.get("Decision_Rules", "{}")))
            for key, value in decision_rules.items():
                if key == "must_have" or key.startswith("must_have"):
                    must_have_features.append(value)
        except json.JSONDecodeError:
            pass

        conversion_focus = self._determine_conversion_focus(category)

        return {
            "pattern": rule.get("Recommended_Pattern", ""),
            "style_priority": [s.strip() for s in rule.get("Style_Priority", "").split("+")],
            "color_mood": rule.get("Color_Mood", ""),
            "typography_mood": rule.get("Typography_Mood", ""),
            "key_effects": rule.get("Key_Effects", ""),
            "anti_patterns": rule.get("Anti_Patterns", ""),
            "decision_rules": decision_rules,
            "severity": rule.get("Severity", "MEDIUM"),
            "must_have_features": must_have_features,
            "conversion_focus": conversion_focus
        }

    def _determine_conversion_focus(self, category: str) -> str:
        """Determine conversion focus based on app category."""
        category_lower = category.lower()

        conversion_map: dict[str, str] = {
            "e-commerce": "Purchase conversion, Add to cart, Quick checkout",
            "fintech": "Trust building, Security perception, Transaction completion",
            "banking": "Trust building, Security perception, Transaction completion",
            "health": "Appointment booking, Trust signals, Accessibility",
            "fitness": "Engagement, Progress motivation, Habit formation",
            "social": "Engagement, Retention, Content sharing",
            "education": "Progress tracking, Completion rates, Engagement",
            "productivity": "Task completion, Efficiency, Quick actions",
            "food": "Order conversion, Reorder, Quick checkout",
            "travel": "Booking conversion, Search efficiency, Trust",
            "gaming": "Engagement, Retention, In-app purchases",
        }

        for key, focus in conversion_map.items():
            if key in category_lower:
                return focus

        return "User engagement and task completion"

    def _select_best_match(self, results: list[dict[str, Any]], priority_keywords: list[str]) -> dict[str, Any]:
        """Select best matching result based on priority keywords."""
        if not results:
            return {}

        if not priority_keywords:
            return results[0]

        for priority in priority_keywords:
            priority_lower = priority.lower().strip()
            for result in results:
                style_name = result.get("Style Category", "").lower()
                if priority_lower in style_name or style_name in priority_lower:
                    return result

        scored: list[tuple[int, dict[str, Any]]] = []
        for result in results:
            result_str = str(result).lower()
            score = 0
            for kw in priority_keywords:
                kw_lower = kw.lower().strip()
                if kw_lower in result.get("Style Category", "").lower():
                    score += 10
                elif kw_lower in result.get("Keywords", "").lower():
                    score += 3
                elif kw_lower in result_str:
                    score += 1
            scored.append((score, result))

        scored.sort(key=lambda x: x[0], reverse=True)
        return scored[0][1] if scored and scored[0][0] > 0 else results[0]

    def _extract_results(self, search_result: dict[str, Any]) -> list[dict[str, Any]]:
        """Extract results list from search result dict."""
        return search_result.get("results", [])

    def generate(self, query: str, project_name: str | None = None) -> dict[str, Any]:
        """Generate complete design system recommendation with landing pattern intelligence."""
        product_result = search(query, "product", 1)
        product_results = product_result.get("results", [])
        category = "General"
        product_info = {}
        if product_results:
            product_info = product_results[0]
            category = product_info.get("Product Type", "General")

        reasoning = self._apply_reasoning(category, {})
        style_priority = reasoning.get("style_priority", [])

        search_results = self._multi_domain_search(query, style_priority)
        search_results["product"] = product_result

        style_results = self._extract_results(search_results.get("style", {}))
        color_results = self._extract_results(search_results.get("color", {}))
        typography_results = self._extract_results(search_results.get("typography", {}))
        pattern_results = self._extract_results(search_results.get("pattern", {}))
        architect_results = self._extract_results(search_results.get("architect", {}))
        landing_results = self._extract_results(search_results.get("landing", {}))

        best_style = self._select_best_match(style_results, reasoning.get("style_priority", []))
        best_color = color_results[0] if color_results else {}
        best_typography = typography_results[0] if typography_results else {}
        best_landing = landing_results[0] if landing_results else {}

        style_effects = best_style.get("Effects & Animation", "")
        reasoning_effects = reasoning.get("key_effects", "")
        combined_effects = style_effects if style_effects else reasoning_effects

        landing_effects = best_landing.get("Recommended Effects", "")
        if landing_effects and not combined_effects:
            combined_effects = landing_effects

        return {
            "project_name": project_name or query.upper(),
            "category": category,
            "pattern": {
                "name": reasoning.get("pattern", "Clean Architecture"),
                "architecture": architect_results[0].get("layer", "") if architect_results else "Feature-First",
                "state_management": "ViewModel + StateFlow",
                "recommended_patterns": [p.get("pattern_name", "") for p in pattern_results[:3]]
            },
            "screen_pattern": {
                "name": best_landing.get("Pattern Name", "Hero + Features + CTA"),
                "sections": best_landing.get("Section Order", "Hero > Features > CTA"),
                "cta_placement": best_landing.get("Primary CTA Placement", "Bottom + Sticky"),
                "color_strategy": best_landing.get("Color Strategy", ""),
                "conversion_optimization": best_landing.get("Conversion Optimization", "")
            },
            "style": {
                "name": best_style.get("Style Category", "Material 3"),
                "type": best_style.get("Type", "General"),
                "effects": style_effects,
                "keywords": best_style.get("Keywords", ""),
                "best_for": best_style.get("Best For", ""),
                "do_not_use": best_style.get("Do Not Use For", "")
            },
            "colors": {
                "primary": best_color.get("Primary (Hex)", "#2563EB"),
                "secondary": best_color.get("Secondary (Hex)", "#3B82F6"),
                "cta": best_color.get("CTA (Hex)", "#F97316"),
                "background": "#FFFFFF",
                "surface": "#F8FAFC",
                "text": "#1E293B",
                "notes": best_color.get("Notes", ""),
                "strategy": best_landing.get("Color Strategy", reasoning.get("color_mood", ""))
            },
            "typography": {
                "heading": best_typography.get("Heading Font", "Roboto"),
                "body": best_typography.get("Body Font", "Roboto"),
                "mood": best_typography.get("Mood/Style Keywords", reasoning.get("typography_mood", "")),
                "best_for": best_typography.get("Best For", ""),
                "google_fonts_url": best_typography.get("Google Fonts URL", "")
            },
            "key_effects": combined_effects,
            "anti_patterns": reasoning.get("anti_patterns", ""),
            "decision_rules": reasoning.get("decision_rules", {}),
            "severity": reasoning.get("severity", "MEDIUM"),
            "conversion_focus": reasoning.get("conversion_focus", ""),
            "must_have_features": reasoning.get("must_have_features", [])
        }


# ============ OUTPUT FORMATTERS ============
BOX_WIDTH = 90

def format_ascii_box(design_system: dict[str, Any]) -> str:
    """Format design system as ASCII box for Android apps with screen pattern intelligence."""
    project = design_system.get("project_name", "PROJECT")
    pattern = design_system.get("pattern", {})
    screen_pattern = design_system.get("screen_pattern", {})
    style = design_system.get("style", {})
    colors = design_system.get("colors", {})
    typography = design_system.get("typography", {})
    effects = design_system.get("key_effects", "")
    anti_patterns = design_system.get("anti_patterns", "")
    conversion_focus = design_system.get("conversion_focus", "")
    must_have_features = design_system.get("must_have_features", [])

    def wrap_text(text: str, prefix: str, width: int) -> list[str]:
        if not text:
            return []
        words = text.split()
        lines: list[str] = []
        current_line = prefix
        for word in words:
            if len(current_line) + len(word) + 1 <= width - 2:
                current_line += (" " if current_line != prefix else "") + word
            else:
                if current_line != prefix:
                    lines.append(current_line)
                current_line = prefix + word
        if current_line != prefix:
            lines.append(current_line)
        return lines

    lines: list[str] = []
    w = BOX_WIDTH - 1

    lines.append("+" + "-" * w + "+")
    lines.append(f"|  TARGET: {project} - ANDROID DESIGN SYSTEM".ljust(BOX_WIDTH) + "|")
    lines.append("+" + "-" * w + "+")
    lines.append("|" + " " * BOX_WIDTH + "|")

    if screen_pattern.get("name"):
        lines.append(f"|  SCREEN PATTERN: {screen_pattern.get('name', '')}".ljust(BOX_WIDTH) + "|")
        if screen_pattern.get("sections"):
            sections_str = screen_pattern.get("sections", "")[:65]
            lines.append(f"|     Sections: {sections_str}".ljust(BOX_WIDTH) + "|")
        if screen_pattern.get("cta_placement"):
            lines.append(f"|     CTA: {screen_pattern.get('cta_placement', '')}".ljust(BOX_WIDTH) + "|")
        if screen_pattern.get("conversion_optimization"):
            for line in wrap_text(f"Conversion: {screen_pattern.get('conversion_optimization', '')}", "|     ", BOX_WIDTH):
                lines.append(line.ljust(BOX_WIDTH) + "|")
        lines.append("|" + " " * BOX_WIDTH + "|")

    lines.append(f"|  ARCHITECTURE: {pattern.get('name', '')}".ljust(BOX_WIDTH) + "|")
    lines.append(f"|     Structure: Feature-First / Clean Architecture".ljust(BOX_WIDTH) + "|")
    lines.append(f"|     State: {pattern.get('state_management', 'ViewModel + StateFlow')}".ljust(BOX_WIDTH) + "|")
    if pattern.get('recommended_patterns'):
        patterns_str = ", ".join(filter(None, pattern.get('recommended_patterns', [])))[:60]
        lines.append(f"|     Patterns: {patterns_str}".ljust(BOX_WIDTH) + "|")
    lines.append("|" + " " * BOX_WIDTH + "|")

    lines.append(f"|  UI STYLE: {style.get('name', '')}".ljust(BOX_WIDTH) + "|")
    if style.get("keywords"):
        for line in wrap_text(f"Keywords: {style.get('keywords', '')}", "|     ", BOX_WIDTH):
            lines.append(line.ljust(BOX_WIDTH) + "|")
    if style.get("best_for"):
        for line in wrap_text(f"Best For: {style.get('best_for', '')}", "|     ", BOX_WIDTH):
            lines.append(line.ljust(BOX_WIDTH) + "|")
    lines.append("|" + " " * BOX_WIDTH + "|")

    lines.append("|  COLOR PALETTE:".ljust(BOX_WIDTH) + "|")
    lines.append(f"|     Primary:    {colors.get('primary', '')}".ljust(BOX_WIDTH) + "|")
    lines.append(f"|     Secondary:  {colors.get('secondary', '')}".ljust(BOX_WIDTH) + "|")
    lines.append(f"|     CTA:        {colors.get('cta', '')}".ljust(BOX_WIDTH) + "|")
    lines.append(f"|     Background: {colors.get('background', '')}".ljust(BOX_WIDTH) + "|")
    lines.append(f"|     Surface:    {colors.get('surface', '')}".ljust(BOX_WIDTH) + "|")
    lines.append(f"|     Text:       {colors.get('text', '')}".ljust(BOX_WIDTH) + "|")
    if colors.get("notes"):
        for line in wrap_text(f"Notes: {colors.get('notes', '')}", "|     ", BOX_WIDTH):
            lines.append(line.ljust(BOX_WIDTH) + "|")
    if colors.get("strategy"):
        for line in wrap_text(f"Strategy: {colors.get('strategy', '')}", "|     ", BOX_WIDTH):
            lines.append(line.ljust(BOX_WIDTH) + "|")
    lines.append("|" + " " * BOX_WIDTH + "|")

    lines.append(f"|  TYPOGRAPHY: {typography.get('heading', '')} / {typography.get('body', '')}".ljust(BOX_WIDTH) + "|")
    if typography.get("mood"):
        for line in wrap_text(f"Mood: {typography.get('mood', '')}", "|     ", BOX_WIDTH):
            lines.append(line.ljust(BOX_WIDTH) + "|")
    if typography.get("best_for"):
        for line in wrap_text(f"Best For: {typography.get('best_for', '')}", "|     ", BOX_WIDTH):
            lines.append(line.ljust(BOX_WIDTH) + "|")
    lines.append("|" + " " * BOX_WIDTH + "|")

    if effects:
        lines.append("|  KEY EFFECTS:".ljust(BOX_WIDTH) + "|")
        for line in wrap_text(effects, "|     ", BOX_WIDTH):
            lines.append(line.ljust(BOX_WIDTH) + "|")
        lines.append("|" + " " * BOX_WIDTH + "|")

    if conversion_focus:
        lines.append("|  CONVERSION FOCUS:".ljust(BOX_WIDTH) + "|")
        for line in wrap_text(conversion_focus, "|     ", BOX_WIDTH):
            lines.append(line.ljust(BOX_WIDTH) + "|")
        lines.append("|" + " " * BOX_WIDTH + "|")

    if must_have_features:
        lines.append("|  MUST-HAVE FEATURES:".ljust(BOX_WIDTH) + "|")
        for feature in must_have_features:
            lines.append(f"|     ✓ {feature}".ljust(BOX_WIDTH) + "|")
        lines.append("|" + " " * BOX_WIDTH + "|")

    if anti_patterns:
        lines.append("|  AVOID (Anti-patterns):".ljust(BOX_WIDTH) + "|")
        for line in wrap_text(anti_patterns, "|     ", BOX_WIDTH):
            lines.append(line.ljust(BOX_WIDTH) + "|")
        lines.append("|" + " " * BOX_WIDTH + "|")

    lines.append("|  PRE-DELIVERY CHECKLIST:".ljust(BOX_WIDTH) + "|")
    checklist_items = [
        "[ ] Compose previews for all screens",
        "[ ] Proper ViewModel scoping and state hoisting",
        "[ ] Material 3 theme tokens used consistently",
        "[ ] Responsive: phone, tablet, large screen layouts",
        "[ ] Accessibility: contentDescription, touch targets >= 48dp",
        "[ ] Performance: LazyColumn/Row for long lists, no main-thread blocking",
        "[ ] Error handling: sealed UI state with loading/error/success"
    ]
    for item in checklist_items:
        lines.append(f"|     {item}".ljust(BOX_WIDTH) + "|")
    lines.append("|" + " " * BOX_WIDTH + "|")

    lines.append("+" + "-" * w + "+")

    return "\n".join(lines)


def format_markdown(design_system: dict[str, Any]) -> str:
    """Format design system as markdown with screen pattern intelligence."""
    project = design_system.get("project_name", "PROJECT")
    pattern = design_system.get("pattern", {})
    screen_pattern = design_system.get("screen_pattern", {})
    style = design_system.get("style", {})
    colors = design_system.get("colors", {})
    typography = design_system.get("typography", {})
    effects = design_system.get("key_effects", "")
    anti_patterns = design_system.get("anti_patterns", "")
    conversion_focus = design_system.get("conversion_focus", "")
    must_have_features = design_system.get("must_have_features", [])

    lines: list[str] = []
    lines.append(f"## Android Design System: {project}")
    lines.append("")

    if screen_pattern.get("name"):
        lines.append("### Screen Pattern")
        lines.append(f"- **Pattern:** {screen_pattern.get('name', '')}")
        if screen_pattern.get("sections"):
            lines.append(f"- **Sections:** {screen_pattern.get('sections', '')}")
        if screen_pattern.get("cta_placement"):
            lines.append(f"- **CTA Placement:** {screen_pattern.get('cta_placement', '')}")
        if screen_pattern.get("conversion_optimization"):
            lines.append(f"- **Conversion:** {screen_pattern.get('conversion_optimization', '')}")
        lines.append("")

    lines.append("### Architecture")
    lines.append(f"- **Pattern:** {pattern.get('name', '')}")
    lines.append(f"- **Structure:** Feature-First / Clean Architecture")
    lines.append(f"- **State Management:** {pattern.get('state_management', 'ViewModel + StateFlow')}")
    if pattern.get('recommended_patterns'):
        patterns_str = ", ".join(filter(None, pattern.get('recommended_patterns', [])))
        lines.append(f"- **Recommended Patterns:** {patterns_str}")
    lines.append("")

    lines.append("### UI Style")
    lines.append(f"- **Name:** {style.get('name', '')}")
    if style.get('keywords'):
        lines.append(f"- **Keywords:** {style.get('keywords', '')}")
    if style.get('best_for'):
        lines.append(f"- **Best For:** {style.get('best_for', '')}")
    if style.get('do_not_use'):
        lines.append(f"- **Do Not Use For:** {style.get('do_not_use', '')}")
    lines.append("")

    lines.append("### Color Palette")
    lines.append(f"| Role | Hex | Compose |")
    lines.append(f"|------|-----|---------|")
    lines.append(f"| Primary | `{colors.get('primary', '')}` | `Color(0xFF{colors.get('primary', '#2563EB')[1:]})` |")
    lines.append(f"| Secondary | `{colors.get('secondary', '')}` | `Color(0xFF{colors.get('secondary', '#3B82F6')[1:]})` |")
    lines.append(f"| CTA | `{colors.get('cta', '')}` | `Color(0xFF{colors.get('cta', '#F97316')[1:]})` |")
    lines.append(f"| Background | `{colors.get('background', '')}` | `Color(0xFF{colors.get('background', '#FFFFFF')[1:]})` |")
    lines.append(f"| Surface | `{colors.get('surface', '')}` | `Color(0xFF{colors.get('surface', '#F8FAFC')[1:]})` |")
    lines.append(f"| Text | `{colors.get('text', '')}` | `Color(0xFF{colors.get('text', '#1E293B')[1:]})` |")
    if colors.get("notes"):
        lines.append(f"\n*Notes: {colors.get('notes', '')}*")
    if colors.get("strategy"):
        lines.append(f"\n*Color Strategy: {colors.get('strategy', '')}*")
    lines.append("")

    lines.append("### Typography")
    lines.append(f"- **Heading:** {typography.get('heading', '')}")
    lines.append(f"- **Body:** {typography.get('body', '')}")
    if typography.get("mood"):
        lines.append(f"- **Mood:** {typography.get('mood', '')}")
    if typography.get("best_for"):
        lines.append(f"- **Best For:** {typography.get('best_for', '')}")
    if typography.get("google_fonts_url"):
        lines.append(f"- **Google Fonts:** {typography.get('google_fonts_url', '')}")
    lines.append("")

    if effects:
        lines.append("### Key Effects")
        lines.append(f"{effects}")
        lines.append("")

    if conversion_focus:
        lines.append("### Conversion Focus")
        lines.append(f"{conversion_focus}")
        lines.append("")

    if must_have_features:
        lines.append("### Must-Have Features")
        for feature in must_have_features:
            lines.append(f"- ✓ {feature}")
        lines.append("")

    if anti_patterns:
        newline_bullet = '\n- '
        lines.append("### Avoid (Anti-patterns)")
        lines.append(f"- {anti_patterns.replace(' + ', newline_bullet)}")
        lines.append("")

    lines.append("### Pre-Delivery Checklist")
    lines.append("- [ ] Compose previews for all screens")
    lines.append("- [ ] Proper ViewModel scoping and state hoisting")
    lines.append("- [ ] Material 3 theme tokens used consistently")
    lines.append("- [ ] Responsive: phone, tablet, large screen layouts")
    lines.append("- [ ] Accessibility: contentDescription, touch targets >= 48dp")
    lines.append("- [ ] Performance: LazyColumn/Row for long lists")
    lines.append("- [ ] Error handling: sealed UI state with loading/error/success")
    lines.append("")

    return "\n".join(lines)


# ============ PERSISTENCE FUNCTIONS ============
def persist_design_system(design_system: dict[str, Any], page: str | None = None, output_dir: str | None = None, page_query: str | None = None) -> dict[str, Any]:
    """
    Persist design system to design-system/<project>/ folder using Master + Overrides pattern.
    """
    base_dir = Path(output_dir) if output_dir else Path.cwd()

    project_name = design_system.get("project_name", "default")
    project_slug = project_name.lower().replace(' ', '-')

    design_system_dir = base_dir / "design-system" / project_slug
    pages_dir = design_system_dir / "pages"

    created_files: list[str] = []

    design_system_dir.mkdir(parents=True, exist_ok=True)
    pages_dir.mkdir(parents=True, exist_ok=True)

    master_file = design_system_dir / "MASTER.md"

    master_content = format_master_md(design_system)
    with open(master_file, 'w', encoding='utf-8') as f:
        f.write(master_content)
    created_files.append(str(master_file))

    if page:
        page_file = pages_dir / f"{page.lower().replace(' ', '-')}.md"
        page_content = format_page_override_md(design_system, page, page_query)
        with open(page_file, 'w', encoding='utf-8') as f:
            f.write(page_content)
        created_files.append(str(page_file))

    return {
        "status": "success",
        "design_system_dir": str(design_system_dir),
        "created_files": created_files
    }


def format_master_md(design_system: dict[str, Any]) -> str:
    """Format design system as MASTER.md with hierarchical override logic."""
    project = design_system.get("project_name", "PROJECT")
    pattern = design_system.get("pattern", {})
    style = design_system.get("style", {})
    colors = design_system.get("colors", {})
    typography = design_system.get("typography", {})
    effects = design_system.get("key_effects", "")
    anti_patterns = design_system.get("anti_patterns", "")

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    lines: list[str] = []

    lines.append("# Android Design System Master File")
    lines.append("")
    lines.append("> **LOGIC:** When building a specific screen, first check `design-system/pages/[screen-name].md`.")
    lines.append("> If that file exists, its rules **override** this Master file.")
    lines.append("> If not, strictly follow the rules below.")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append(f"**Project:** {project}")
    lines.append(f"**Generated:** {timestamp}")
    lines.append(f"**Category:** {design_system.get('category', 'General')}")
    lines.append("")
    lines.append("---")
    lines.append("")

    lines.append("## Architecture")
    lines.append("")
    lines.append(f"- **Pattern:** {pattern.get('name', 'Clean Architecture')}")
    lines.append(f"- **Structure:** Feature-First")
    lines.append(f"- **State Management:** {pattern.get('state_management', 'ViewModel + StateFlow')}")
    lines.append("")
    lines.append("### Module Structure")
    lines.append("```")
    lines.append("app/src/main/java/com/example/")
    lines.append("├── core/                    # Shared utilities, constants, themes")
    lines.append("│   ├── theme/")
    lines.append("│   ├── util/")
    lines.append("│   └── ui/                  # Reusable composables")
    lines.append("├── feature/")
    lines.append("│   └── [feature_name]/")
    lines.append("│       ├── data/            # Repositories, data sources, DTOs")
    lines.append("│       ├── domain/          # Use cases, models")
    lines.append("│       └── presentation/    # Screens, ViewModels, UI state")
    lines.append("└── App.kt")
    lines.append("```")
    lines.append("")

    lines.append("## Global Rules")
    lines.append("")

    lines.append("### Color Palette")
    lines.append("")
    lines.append("| Role | Hex | Compose Color |")
    lines.append("|------|-----|---------------|")
    primary_hex = colors.get('primary', '#2563EB').lstrip('#')
    secondary_hex = colors.get('secondary', '#3B82F6').lstrip('#')
    cta_hex = colors.get('cta', '#F97316').lstrip('#')
    bg_hex = colors.get('background', '#FFFFFF').lstrip('#')
    surface_hex = colors.get('surface', '#F8FAFC').lstrip('#')
    text_hex = colors.get('text', '#1E293B').lstrip('#')

    lines.append(f"| Primary | `#{primary_hex}` | `Color(0xFF{primary_hex.upper()})` |")
    lines.append(f"| Secondary | `#{secondary_hex}` | `Color(0xFF{secondary_hex.upper()})` |")
    lines.append(f"| CTA/Accent | `#{cta_hex}` | `Color(0xFF{cta_hex.upper()})` |")
    lines.append(f"| Background | `#{bg_hex}` | `Color(0xFF{bg_hex.upper()})` |")
    lines.append(f"| Surface | `#{surface_hex}` | `Color(0xFF{surface_hex.upper()})` |")
    lines.append(f"| Text | `#{text_hex}` | `Color(0xFF{text_hex.upper()})` |")
    lines.append("")

    if colors.get("notes"):
        lines.append(f"**Color Notes:** {colors.get('notes', '')}")
        lines.append("")

    lines.append("### Typography")
    lines.append("")
    lines.append(f"- **Heading Font:** {typography.get('heading', 'Roboto')}")
    lines.append(f"- **Body Font:** {typography.get('body', 'Roboto')}")
    if typography.get("mood"):
        lines.append(f"- **Mood:** {typography.get('mood', '')}")
    if typography.get("google_fonts_url"):
        lines.append(f"- **Google Fonts:** [{typography.get('heading', '')} + {typography.get('body', '')}]({typography.get('google_fonts_url', '')})")
    lines.append("")

    lines.append("**Material 3 Type Scale:**")
    lines.append("```kotlin")
    lines.append("// Display")
    lines.append("displayLarge: 57.sp, displayMedium: 45.sp, displaySmall: 36.sp")
    lines.append("// Headline")
    lines.append("headlineLarge: 32.sp, headlineMedium: 28.sp, headlineSmall: 24.sp")
    lines.append("// Title")
    lines.append("titleLarge: 22.sp, titleMedium: 16.sp, titleSmall: 14.sp")
    lines.append("// Body")
    lines.append("bodyLarge: 16.sp, bodyMedium: 14.sp, bodySmall: 12.sp")
    lines.append("// Label")
    lines.append("labelLarge: 14.sp, labelMedium: 12.sp, labelSmall: 11.sp")
    lines.append("```")
    lines.append("")

    lines.append("### Spacing")
    lines.append("")
    lines.append("| Token | Value | Usage |")
    lines.append("|-------|-------|-------|")
    lines.append("| `xs` | `4.dp` | Tight gaps |")
    lines.append("| `sm` | `8.dp` | Icon gaps, inline spacing |")
    lines.append("| `md` | `16.dp` | Standard padding |")
    lines.append("| `lg` | `24.dp` | Section padding |")
    lines.append("| `xl` | `32.dp` | Large gaps |")
    lines.append("| `xxl` | `48.dp` | Section margins |")
    lines.append("")

    lines.append("### Corner Radius")
    lines.append("")
    lines.append("| Token | Value | Usage |")
    lines.append("|-------|-------|-------|")
    lines.append("| `xs` | `4.dp` | Small chips, badges |")
    lines.append("| `sm` | `8.dp` | Buttons, inputs |")
    lines.append("| `md` | `12.dp` | Cards |")
    lines.append("| `lg` | `16.dp` | Modals, bottom sheets |")
    lines.append("| `xl` | `24.dp` | Large containers |")
    lines.append("| `full` | `9999.dp` | Pills, circular |")
    lines.append("")

    lines.append("---")
    lines.append("")
    lines.append("## Style Guidelines")
    lines.append("")
    lines.append(f"**Style:** {style.get('name', 'Material 3')}")
    lines.append("")
    if style.get("keywords"):
        lines.append(f"**Keywords:** {style.get('keywords', '')}")
        lines.append("")
    if style.get("best_for"):
        lines.append(f"**Best For:** {style.get('best_for', '')}")
        lines.append("")
    if effects:
        lines.append(f"**Key Effects:** {effects}")
        lines.append("")

    lines.append("---")
    lines.append("")
    lines.append("## Anti-Patterns (Do NOT Use)")
    lines.append("")
    if anti_patterns:
        anti_list = [a.strip() for a in anti_patterns.split("+")]
        for anti in anti_list:
            if anti:
                lines.append(f"- ❌ {anti}")
    lines.append("")
    lines.append("### Android-Specific Forbidden Patterns")
    lines.append("")
    lines.append("- ❌ **God Activities/Fragments** — Activities > 200 lines, split into composables")
    lines.append("- ❌ **Business logic in UI** — Move to ViewModel/UseCase/Domain layer")
    lines.append("- ❌ **Blocking main thread** — Use coroutines with proper Dispatchers")
    lines.append("- ❌ **MutableState abuse** — Use StateFlow for complex state")
    lines.append("- ❌ **Hardcoded strings/colors** — Use theme and string resources")
    lines.append("- ❌ **Missing error states** — Always handle loading/error/empty with sealed classes")
    lines.append("")

    lines.append("---")
    lines.append("")
    lines.append("## Pre-Delivery Checklist")
    lines.append("")
    lines.append("Before delivering any Android code, verify:")
    lines.append("")
    lines.append("- [ ] Compose previews for all screens and components")
    lines.append("- [ ] Proper ViewModel scoping (no leaked references)")
    lines.append("- [ ] Material 3 theme tokens (no hardcoded colors/sizes)")
    lines.append("- [ ] Responsive: works on phone, tablet, foldable")
    lines.append("- [ ] Accessibility: contentDescription, touch targets >= 48dp")
    lines.append("- [ ] Performance: LazyColumn/Row for lists, no main-thread blocking")
    lines.append("- [ ] State management: immutable UiState, one-way data flow")
    lines.append("- [ ] Theme: colors and text styles from MaterialTheme")
    lines.append("- [ ] Error handling: sealed UiState with Loading/Success/Error")
    lines.append("- [ ] Null safety: no force unwrapping (!!)")
    lines.append("")

    return "\n".join(lines)


def format_page_override_md(design_system: dict[str, Any], page: str, page_query: str | None = None) -> str:
    """Format a page-specific override file."""
    project = design_system.get("project_name", "PROJECT")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    colors = design_system.get("colors", {})
    typography = design_system.get("typography", {})

    lines: list[str] = []

    lines.append(f"# Page Override: {page.title()}")
    lines.append("")
    lines.append(f"> This file overrides `MASTER.md` for the **{page}** screen only.")
    lines.append(f"> Generated: {timestamp}")
    lines.append(f"> Project: {project}")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Screen-Specific Rules")
    lines.append("")
    lines.append(f"### {page.title()} Screen")
    lines.append("")
    lines.append("**Layout:**")
    lines.append("- Top: TopAppBar with title")
    lines.append("- Content: scrollable area")
    lines.append("- Bottom: action buttons or navigation")
    lines.append("")
    lines.append("**Color Overrides:** _(inherit from MASTER unless specified)_")
    lines.append("")
    lines.append("| Element | Color | Notes |")
    lines.append("|---------|-------|-------|")
    lines.append(f"| Header | `{colors.get('primary', '')}` | Inherit |")
    lines.append(f"| CTA Button | `{colors.get('cta', '')}` | Inherit |")
    lines.append("| _custom_ | _specify_ | _override reason_ |")
    lines.append("")
    lines.append("**Typography Overrides:** _(inherit from MASTER unless specified)_")
    lines.append("")
    lines.append(f"- Heading: {typography.get('heading', 'Roboto')}")
    lines.append(f"- Body: {typography.get('body', 'Roboto')}")
    lines.append("")
    lines.append("**Spacing Overrides:** _(inherit from MASTER unless specified)_")
    lines.append("")
    lines.append("- Standard padding: 16.dp (md)")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Compose Structure")
    lines.append("")
    lines.append("```kotlin")
    page_pascal = page.replace("-", " ").replace("_", " ").title().replace(" ", "")
    lines.append(f"@Composable")
    lines.append(f"fun {page_pascal}Screen(")
    lines.append(f"    viewModel: {page_pascal}ViewModel = hiltViewModel()")
    lines.append(f") {{")
    lines.append(f"    val uiState by viewModel.uiState.collectAsStateWithLifecycle()")
    lines.append(f"")
    lines.append(f"    when (uiState) {{")
    lines.append(f"        is UiState.Loading -> LoadingIndicator()")
    lines.append(f"        is UiState.Success -> {page_pascal}Content(data = uiState.data)")
    lines.append(f"        is UiState.Error -> ErrorScreen(message = uiState.message)")
    lines.append(f"    }}")
    lines.append(f"}}")
    lines.append("```")
    lines.append("")

    return "\n".join(lines)


# ============ PUBLIC API ============
def generate_design_system(
    query: str,
    project_name: str | None = None,
    output_format: str = "ascii",
    persist: bool = False,
    page: str | None = None,
    output_dir: str | None = None
) -> str:
    """
    Main entry point for design system generation.

    Args:
        query: Product/app description query
        project_name: Optional project name
        output_format: 'ascii' or 'markdown'
        persist: Whether to save to disk
        page: Optional page name for override file
        output_dir: Output directory for persistence

    Returns:
        Formatted design system string
    """
    generator = DesignSystemGenerator()
    design_system = generator.generate(query, project_name)

    if persist:
        persist_design_system(design_system, page=page, output_dir=output_dir, page_query=query)

    if output_format == "markdown":
        return format_markdown(design_system)
    else:
        return format_ascii_box(design_system)

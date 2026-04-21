import { existsSync } from 'node:fs';
import { join } from 'node:path';
import type { AIType } from '../types/index.js';

export function detectAIType(): { detected: AIType[]; suggested: AIType | null } {
    const cwd = process.cwd();
    const detected: AIType[] = [];

    // Claude
    if (existsSync(join(cwd, '.claude')) || existsSync(join(cwd, 'CLAUDE.md'))) {
        detected.push('claude');
    }

    // Cursor
    if (existsSync(join(cwd, '.cursor')) || existsSync(join(cwd, '.cursorrules'))) {
        detected.push('cursor');
    }

    // Windsurf
    if (existsSync(join(cwd, '.windsurf')) || existsSync(join(cwd, '.codeium'))) {
        detected.push('windsurf');
    }

    // Copilot
    if (existsSync(join(cwd, '.github', 'prompts'))) {
        detected.push('copilot');
    }

    // Agent
    if (existsSync(join(cwd, '.agents'))) {
        detected.push('antigravity');
    }

    // Continue
    if (existsSync(join(cwd, '.continue'))) {
        detected.push('continue');
    }

    // vscode
    if (existsSync(join(cwd, '.vscode'))) {
        detected.push('vscode');
    }

    return {
        detected,
        suggested: detected.length > 0 ? detected[0] : null,
    };
}

export function getAITypeDescription(type: AIType): string {
    const descriptions: Record<AIType, string> = {
        claude: 'Claude Code (CLAUDE.md)',
        cursor: 'Cursor (.cursor/rules)',
        windsurf: 'Windsurf (.windsurf/rules)',
        antigravity: 'Antigravity (.agents/rules)',
        copilot: 'GitHub Copilot (.github/prompts)',
        kiro: 'Kiro (.kiro/rules)',
        roocode: 'Roo Code (.roo/rules)',
        codex: 'Codex (.codex/rules)',
        qoder: 'Qoder (.qoder/rules)',
        gemini: 'Gemini CLI (.gemini/rules)',
        trae: 'Trae (.trae/rules)',
        codebuddy: 'CodeBuddy (.codebuddy/rules)',
        opencode: 'OpenCode (.opencode/rules)',
        continue: 'Continue (.continue/rules)',
        junie: 'Junie (.junie/rules)',
        vscode: 'VS Code (.vscode/rules)',
        all: 'All Assistants (Install everything)',
    };
    return descriptions[type] || type;
}

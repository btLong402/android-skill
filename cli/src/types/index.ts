export const AI_TYPES = [
    'claude',
    'cursor',
    'windsurf',
    'antigravity',
    'copilot',
    'kiro',
    'roocode',
    'codex',
    'qoder',
    'gemini',
    'trae',
    'codebuddy',
    'opencode',
    'continue',
    'junie',
    'vscode',
    'all',
] as const;

export type AIType = (typeof AI_TYPES)[number];

export interface PlatformConfig {
    title: string;
    description: string;
    installType: 'full' | 'reference';
    template?: string;
    frontmatter: Record<string, string> | null;
    skillOrWorkflow: 'skill' | 'workflow';
    scriptPath: string;
    sections: {
        quickReference: boolean;
    };
    rulesFile: {
        path: string;
        mode: 'append' | 'create';
    } | null;
    folderStructure: {
        root: string;
        skillPath: string;
        filename: string;
    };
}

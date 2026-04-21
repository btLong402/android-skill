import { readFile, mkdir, writeFile, cp, access, readdir } from 'node:fs/promises';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import type { AIType, PlatformConfig } from '../types/index.js';

const __dirname = dirname(fileURLToPath(import.meta.url));
const ASSETS_DIR = join(__dirname, '..', '..', 'assets');

const AI_TO_PLATFORM: Record<string, string> = {
    claude: 'claude',
    cursor: 'cursor',
    windsurf: 'windsurf',
    antigravity: 'agent',
    copilot: 'copilot',
    kiro: 'kiro',
    roocode: 'roocode',
    codex: 'codex',
    qoder: 'qoder',
    gemini: 'gemini',
    trae: 'trae',
    codebuddy: 'codebuddy',
    opencode: 'opencode',
    continue: 'continue',
    junie: 'junie',
    vscode: 'vscode',
};

async function exists(path: string): Promise<boolean> {
    try {
        await access(path);
        return true;
    } catch {
        return false;
    }
}

export async function loadPlatformConfig(aiType: string): Promise<PlatformConfig> {
    const platformName = AI_TO_PLATFORM[aiType];
    if (!platformName) {
        throw new Error(`Unknown AI type: ${aiType}`);
    }

    const configPath = join(ASSETS_DIR, 'templates', 'platforms', `${platformName}.json`);
    const content = await readFile(configPath, 'utf-8');
    return JSON.parse(content) as PlatformConfig;
}

async function loadTemplate(templateName: string): Promise<string> {
    const templatePath = join(ASSETS_DIR, 'templates', templateName);
    return readFile(templatePath, 'utf-8');
}

function renderFrontmatter(frontmatter: Record<string, string> | null): string {
    if (!frontmatter) return '';

    const lines = ['---'];
    for (const [key, value] of Object.entries(frontmatter)) {
        if (value.includes(':') || value.includes('"') || value.includes('\n')) {
            lines.push(`${key}: "${value.replace(/"/g, '\\"')}"`);
        } else {
            lines.push(`${key}: ${value}`);
        }
    }
    lines.push('---', '');
    return lines.join('\n');
}

export async function renderSkillFile(config: PlatformConfig): Promise<string> {
    const templateFile = config.template || 'skill-content.md';
    let content = await loadTemplate(`base/${templateFile}`);
    const scriptDir = dirname(config.scriptPath);

    let quickReferenceContent = '';
    if (config.sections.quickReference) {
        quickReferenceContent = await loadTemplate('base/quick-reference.md');
        quickReferenceContent = quickReferenceContent.replace(/\{\{SCRIPT_PATH\}\}/g, scriptDir);
    }

    const frontmatter = renderFrontmatter(config.frontmatter);
    const quickRefWithNewline = quickReferenceContent ? '\n' + quickReferenceContent : '';

    content = content
        .replace(/\{\{TITLE\}\}/g, config.title)
        .replace(/\{\{DESCRIPTION\}\}/g, config.description)
        .replace(/\{\{SCRIPT_PATH\}\}/g, scriptDir)
        .replace(/\{\{SKILL_OR_WORKFLOW\}\}/g, config.skillOrWorkflow)
        .replace(/\{\{QUICK_REFERENCE\}\}/g, quickRefWithNewline);

    return frontmatter + content;
}

async function copyDataAndScripts(targetSkillDir: string): Promise<void> {
    const dataSource = join(ASSETS_DIR, 'data');
    const scriptsSource = join(ASSETS_DIR, 'scripts');

    const dataTarget = join(targetSkillDir, 'data');
    const scriptsTarget = join(targetSkillDir, 'scripts');

    if (await exists(dataSource)) {
        await mkdir(dataTarget, { recursive: true });
        await cp(dataSource, dataTarget, { recursive: true });
    }

    if (await exists(scriptsSource)) {
        await mkdir(scriptsTarget, { recursive: true });
        await cp(scriptsSource, scriptsTarget, { recursive: true });
    }
}

async function ensureSharedExists(targetDir: string): Promise<boolean> {
    const sharedDir = join(targetDir, '.shared', 'android-pro-max');

    if (await exists(sharedDir)) {
        return false;
    }

    await mkdir(sharedDir, { recursive: true });
    await copyDataAndScripts(sharedDir);
    return true;
}

async function generateRulesFile(
    targetDir: string,
    config: PlatformConfig
): Promise<number> {
    if (!config.rulesFile) return 0;

    const rulesDir = join(ASSETS_DIR, 'templates', 'base', 'rules');
    if (!await exists(rulesDir)) {
        throw new Error(`Rules directory not found: ${rulesDir}`);
    }

    const ruleFiles = (await readdir(rulesDir))
        .filter(f => f.endsWith('.md'))
        .sort();

    if (ruleFiles.length === 0) return 0;

    if (config.rulesFile.mode === 'append') {
        const rulesFilePath = join(targetDir, config.rulesFile.path);
        const rulesFileDir = dirname(rulesFilePath);
        await mkdir(rulesFileDir, { recursive: true });

        let existing = '';
        if (await exists(rulesFilePath)) {
            existing = await readFile(rulesFilePath, 'utf-8');
            if (existing.includes('Android Pro Max — Agent Rules')) {
                return 0;
            }
            existing += '\n\n';
        }

        const stripFrontmatter = (content: string) => {
            return content.replace(/^---\n[\s\S]*?\n---\n+/, '');
        };

        const allRules: string[] = ['# Android Pro Max — Agent Rules\n'];
        for (const file of ruleFiles) {
            const content = await readFile(join(rulesDir, file), 'utf-8');
            allRules.push(stripFrontmatter(content));
        }

        await writeFile(rulesFilePath, existing + allRules.join('\n---\n\n'), 'utf-8');
    } else {
        const rulesTargetDir = dirname(join(targetDir, config.rulesFile.path));
        await mkdir(rulesTargetDir, { recursive: true });

        const useMdc = config.rulesFile.path.endsWith('.mdc');

        for (const file of ruleFiles) {
            const content = await readFile(join(rulesDir, file), 'utf-8');
            const targetExt = useMdc ? '.mdc' : '.md';
            const targetPath = join(rulesTargetDir, file.replace(/\.md$/, targetExt));
            
            await writeFile(targetPath, content, 'utf-8');
        }
    }
    
    return ruleFiles.length;
}

export async function generatePlatformFiles(
    targetDir: string,
    aiType: string
): Promise<{ folders: string[]; rulesCount: number }> {
    const config = await loadPlatformConfig(aiType);
    const createdFolders: string[] = [];

    const skillDir = join(
        targetDir,
        config.folderStructure.root,
        config.folderStructure.skillPath
    );

    await mkdir(skillDir, { recursive: true });

    const skillContent = await renderSkillFile(config);
    const skillFilePath = join(skillDir, config.folderStructure.filename);
    await writeFile(skillFilePath, skillContent, 'utf-8');
    createdFolders.push(config.folderStructure.root);

    if (config.installType === 'full') {
        await copyDataAndScripts(skillDir);
    } else {
        const createdShared = await ensureSharedExists(targetDir);
        if (createdShared) {
            createdFolders.push('.shared');
        }
    }

    const rulesCount = await generateRulesFile(targetDir, config);

    return { folders: createdFolders, rulesCount };
}

export async function generateAllPlatformFiles(targetDir: string): Promise<{ folders: string[]; rulesCount: number }> {
    const allFolders = new Set<string>();
    let totalRules = 0;

    for (const aiType of Object.keys(AI_TO_PLATFORM)) {
        try {
            const { folders, rulesCount } = await generatePlatformFiles(targetDir, aiType);
            folders.forEach(f => allFolders.add(f));
            totalRules += rulesCount;
        } catch {
        }
    }

    return { folders: Array.from(allFolders), rulesCount: totalRules };
}

export function getSupportedAITypes(): string[] {
    return Object.keys(AI_TO_PLATFORM);
}

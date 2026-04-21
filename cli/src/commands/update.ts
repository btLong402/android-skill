import chalk from 'chalk';
import { initCommand } from './init.js';
import type { AIType } from '../types/index.js';
import { logger } from '../utils/logger.js';

interface UpdateOptions {
    ai?: AIType;
}

export async function updateCommand(options: UpdateOptions): Promise<void> {
    logger.title('🔄 Android Pro Max Skill Update');
    
    logger.info('Updating installed skill files to latest version...');
    
    // For now, update is just a re-init with current settings
    await initCommand({
        ai: options.ai,
        force: true
    });
}

import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';
import chalk from 'chalk';
import { logger } from '../utils/logger.js';

export function versionsCommand(): void {
    const __filename = fileURLToPath(import.meta.url);
    const __dirname = dirname(__filename);
    const pkg = JSON.parse(readFileSync(join(__dirname, '../../package.json'), 'utf-8'));

    logger.title('📋 Android Pro Max — Version Info');
    
    console.log(`${chalk.bold('Installed CLI Version:')} ${chalk.green(pkg.version)}`);
    console.log(`${chalk.bold('Status:')} Up to date`);
    console.log();
    
    console.log(chalk.bold('Release History:'));
    console.log(`  ${chalk.cyan('v1.1.0')} - Major Parity Upgrade: Modular CLI, AI Detection, 16 Platforms`);
    console.log(`  ${chalk.cyan('v1.0.2')} - Bug Fix: Global bin command fix`);
    console.log(`  ${chalk.cyan('v1.0.1')} - Initial Expansion: CSV & Rules parity`);
    console.log(`  ${chalk.cyan('v1.0.0')} - Core Architecture: Brain & Hands separation`);
    console.log();
}

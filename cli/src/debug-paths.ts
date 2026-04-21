import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { existsSync, readdirSync } from 'node:fs';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);
const ASSETS_DIR = join(__dirname, '..', 'assets'); // In src/ index.ts, it's just '..'

console.log('__dirname:', __dirname);
console.log('ASSETS_DIR:', ASSETS_DIR);
console.log('ASSETS_DIR exists:', existsSync(ASSETS_DIR));

if (existsSync(ASSETS_DIR)) {
    console.log('Contents:', readdirSync(ASSETS_DIR));
    const rulesDir = join(ASSETS_DIR, 'templates', 'base', 'rules');
    console.log('rulesDir:', rulesDir);
    console.log('rulesDir exists:', existsSync(rulesDir));
    if (existsSync(rulesDir)) {
        console.log('Rules:', readdirSync(rulesDir));
    }
}

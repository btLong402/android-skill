import chalk from 'chalk';

export const logger = {
    info: (msg: string) => console.log(`${chalk.blue('ℹ')} ${msg}`),
    success: (msg: string) => console.log(`${chalk.green('✔')} ${msg}`),
    warn: (msg: string) => console.log(`${chalk.yellow('⚠')} ${msg}`),
    error: (msg: string) => console.log(`${chalk.red('✖')} ${msg}`),
    title: (msg: string) => {
        console.log();
        console.log(chalk.bold.cyan(msg));
        console.log(chalk.cyan('='.repeat(msg.length)));
        console.log();
    },
};

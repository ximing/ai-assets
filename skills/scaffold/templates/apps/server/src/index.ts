import 'reflect-metadata';
import { createServer } from './app.js';
import { logger } from './utils/logger.js';

const PORT = process.env.PORT || 3000;

async function main() {
  try {
    const app = await createServer();
    
    app.listen(PORT, () => {
      logger.info(`Server started on port ${PORT}`, { port: PORT });
    });
  } catch (error) {
    logger.error('Failed to start server', { error });
    process.exit(1);
  }
}

main();

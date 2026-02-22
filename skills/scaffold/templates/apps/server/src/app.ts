import 'reflect-metadata';
import express from 'express';
import cors from 'cors';
import helmet from 'helmet';
import morgan from 'morgan';
import cookieParser from 'cookie-parser';
import bodyParser from 'body-parser';
import { useExpressServer, useContainer } from 'routing-controllers';
import { Container } from 'typedi';
import { error } from './utils/logger.js';

// 设置 TypeDI 容器
useContainer(Container);

export async function createServer() {
  const app = express();

  // 安全和日志中间件
  app.use(helmet());
  app.use(morgan('combined'));
  app.use(cors({
    origin: process.env.CORS_ORIGIN || 'http://localhost:5173',
    credentials: true,
  }));

  // 请求体解析
  app.use(bodyParser.json({ limit: '10mb' }));
  app.use(bodyParser.urlencoded({ extended: true, limit: '10mb' }));
  app.use(cookieParser());

  // 静态文件服务
  app.use('/attachments', express.static(process.env.ATTACHMENT_LOCAL_PATH || './attachments'));

  // API 路由 - 使用 routing-controllers
  useExpressServer(app, {
    controllers: [__dirname + '/controllers/**/*.js', __dirname + '/controllers/**/*.ts'],
    middlewares: [__dirname + '/middlewares/**/*.js', __dirname + '/middlewares/**/*.ts'],
    defaultErrorHandler: false,
    development: process.env.NODE_ENV === 'development',
  });

  // 全局错误处理
  app.use((err: any, req: express.Request, res: express.Response, next: express.NextFunction) => {
    error('Request error', { error: err.message, stack: err.stack });
    const status = err.status || 500;
    res.status(status).json({
      code: err.code || 'INTERNAL_ERROR',
      message: err.message || 'Internal server error',
    });
  });

  return app;
}

#!/usr/bin/env python3
"""
AIMO 脚手架生成脚本

根据模板生成包含 server、web、client 三个部分的 pnpm monorepo 项目结构
"""

import argparse
import os
import shutil
import json
from pathlib import Path

# 项目根目录
SCRIPT_DIR = Path(__file__).parent
TEMPLATE_ROOT = SCRIPT_DIR.parent / "templates"
PROJECT_NAME = "{{project_name}}"

# 模板目录结构
TEMPLATES = {
    "root": [
        ("package.json", "package.json"),
        ("pnpm-workspace.yaml", "pnpm-workspace.yaml"),
        ("turbo.json", "turbo.json"),
        ("tsconfig.json", "tsconfig.json"),
        (".env.example", "env.example"),
    ],
    "apps/server": [
        ("package.json", "apps/server/package.json"),
        ("tsconfig.json", "apps/server/tsconfig.json"),
        ("src/index.ts", "apps/server/src/index.ts"),
        ("src/app.ts", "apps/server/src/app.ts"),
        ("src/ioc.ts", "apps/server/src/ioc.ts"),
    ],
    "apps/web": [
        ("package.json", "apps/web/package.json"),
        ("tsconfig.json", "apps/web/tsconfig.json"),
        ("vite.config.ts", "apps/web/vite.config.ts"),
        ("tailwind.config.js", "apps/web/tailwind.config.js"),
        ("postcss.config.js", "apps/web/postcss.config.js"),
        ("index.html", "apps/web/index.html"),
        ("src/main.tsx", "apps/web/src/main.tsx"),
        ("src/App.tsx", "apps/web/src/App.tsx"),
        ("src/index.css", "apps/web/src/index.css"),
    ],
    "apps/client": [
        ("package.json", "apps/client/package.json"),
        ("tsconfig.json", "apps/client/tsconfig.json"),
        ("vite.config.ts", "apps/client/vite.config.ts"),
        ("index.html", "apps/client/index.html"),
        ("src/main/index.ts", "apps/client/src/main/index.ts"),
        ("electron-builder.yml", "apps/client/electron-builder.yml"),
    ],
    "packages/dto": [
        ("package.json", "packages/dto/package.json"),
        ("tsconfig.json", "packages/dto/tsconfig.json"),
        ("src/index.ts", "packages/dto/src/index.ts"),
    ],
    "config/eslint-config": [
        ("package.json", "config/eslint-config/package.json"),
        ("base.js", "config/eslint-config/base.js"),
    ],
    "config/typescript-config": [
        ("package.json", "config/typescript-config/package.json"),
        ("base.json", "config/typescript-config/base.json"),
    ],
}


def ensure_dir(path: Path):
    """确保目录存在"""
    path.mkdir(parents=True, exist_ok=True)


def read_template(template_path: str) -> str:
    """读取模板文件"""
    full_path = TEMPLATE_ROOT / template_path
    if not full_path.exists():
        return ""
    with open(full_path, "r", encoding="utf-8") as f:
        return f.read()


def write_file(content: str, dest_path: Path):
    """写入文件"""
    ensure_dir(dest_path.parent)
    with open(dest_path, "w", encoding="utf-8") as f:
        f.write(content)


def process_template(content: str, project_name: str) -> str:
    """处理模板变量"""
    content = content.replace("{{project_name}}", project_name)
    content = content.replace("@aimo", f"@{project_name}")
    return content


def create_scaffold(project_name: str, output_dir: str):
    """创建脚手架"""
    output_path = Path(output_dir)
    base_path = output_path / project_name
    
    if base_path.exists():
        print(f"❌ 目录已存在: {base_path}")
        return False
    
    print(f"📦 创建项目: {project_name}")
    print(f"📂 输出目录: {base_path}")
    
    # 创建目录结构
    for section, files in TEMPLATES.items():
        for file_rel_path, template_rel_path in files:
            # root section 直接放到项目根目录
            if section == "root":
                dest_path = base_path / file_rel_path
                section_display = ""
            else:
                dest_path = base_path / section / file_rel_path
                section_display = section + "/"
            template_content = read_template(template_rel_path)
            
            if template_content:
                processed_content = process_template(template_content, project_name)
                write_file(processed_content, dest_path)
                print(f"  ✅ {section_display}{file_rel_path}")
            else:
                # 创建空目录标记
                ensure_dir(dest_path.parent)
                print(f"  ⚠️ 模板不存在: {template_rel_path}")
    
    # 创建额外目录
    ensure_dir(base_path / "apps/server/src/controllers/v1")
    ensure_dir(base_path / "apps/server/src/services")
    ensure_dir(base_path / "apps/server/src/sources")
    ensure_dir(base_path / "apps/server/src/models")
    ensure_dir(base_path / "apps/server/src/middlewares")
    ensure_dir(base_path / "apps/server/src/utils")
    ensure_dir(base_path / "apps/server/src/config")
    ensure_dir(base_path / "apps/server/src/constants")
    
    ensure_dir(base_path / "apps/web/src/pages")
    ensure_dir(base_path / "apps/web/src/components")
    ensure_dir(base_path / "apps/web/src/services")
    ensure_dir(base_path / "apps/web/src/api")
    ensure_dir(base_path / "apps/web/src/utils")
    ensure_dir(base_path / "apps/web/public")
    
    ensure_dir(base_path / "apps/client/src/preload")
    ensure_dir(base_path / "apps/client/src/renderer")
    ensure_dir(base_path / "apps/client/build")
    ensure_dir(base_path / "apps/client/dist")
    
    print(f"\n🎉 项目 {project_name} 创建完成!")
    print(f"\n下一步:")
    print(f"  1. cd {base_path}")
    print(f"  2. pnpm install")
    print(f"  3. cp .env.example .env")
    print(f"  4. pnpm dev")
    
    return True


def main():
    parser = argparse.ArgumentParser(description="AIMO 脚手架生成工具")
    parser.add_argument("name", help="项目名称")
    parser.add_argument("--output", "-o", default=".", help="输出目录 (默认: 当前目录)")
    
    args = parser.parse_args()
    
    if not create_scaffold(args.name, args.output):
        exit(1)


if __name__ == "__main__":
    main()

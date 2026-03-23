#!/usr/bin/env python3
"""
AI Code Reviewer - 智能代码审查工具
使用 GLM-4.5 提供专业的代码审查服务
"""

import argparse
import json
import sys
import os
from pathlib import Path

from ai_code_reviewer.code_parser import CodeParser
from ai_code_reviewer.ai_analyzer import AIAnalyzer
from ai_code_reviewer.reporter import Reporter


def main():
    parser = argparse.ArgumentParser(
        description="AI Code Reviewer - 使用 AI 智能审查代码质量",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 审查本地代码
  ai-code-reviewer ./my_project

  # 审查 GitHub 仓库
  ai-code-reviewer https://github.com/user/repo

  # 输出 JSON 格式
  ai-code-reviewer ./my_project --format json

  # 设置 API 密钥
  export ZHIPUAI_API_KEY=your_api_key
  ai-code-reviewer ./my_project
        """
    )

    parser.add_argument(
        "source",
        help="代码源：本地路径或 GitHub/GitLab URL"
    )
    parser.add_argument(
        "--api-key",
        help="ZhipuAI API 密钥（也可以通过 ZHIPUAI_API_KEY 环境变量设置）"
    )
    parser.add_argument(
        "--format",
        choices=["json", "html", "markdown", "terminal"],
        default="terminal",
        help="输出格式 (默认: terminal)"
    )
    parser.add_argument(
        "--output",
        "-o",
        help="输出文件路径（不指定则输出到标准输出）"
    )
    parser.add_argument(
        "--language",
        help="代码语言（默认自动检测）"
    )
    parser.add_argument(
        "--max-files",
        type=int,
        default=10,
        help="最大审查文件数 (默认: 10)"
    )

    args = parser.parse_args()

    # 检查 API 密钥
    api_key = args.api_key or os.getenv("ZHIPUAI_API_KEY")
    if not api_key:
        print("错误: 请设置 ZHIPUAI_API_KEY 环境变量或使用 --api-key 参数", file=sys.stderr)
        print("\n获取 API 密钥: https://open.bigmodel.cn/", file=sys.stderr)
        sys.exit(1)

    print("🔍 AI Code Reviewer")
    print("=" * 50)

    # 解析代码
    print(f"\n📂 解析代码源: {args.source}")
    try:
        code_parser = CodeParser()
        files = code_parser.parse_source(args.source)
        print(f"   发现 {len(files)} 个代码文件")
    except Exception as e:
        print(f"错误: {e}", file=sys.stderr)
        sys.exit(1)

    # 限制文件数
    if len(files) > args.max_files:
        print(f"   限制为前 {args.max_files} 个文件")
        files = files[:args.max_files]

    # 分析代码
    print(f"\n🤖 正在使用 GLM-4.5 分析代码...")
    try:
        analyzer = AIAnalyzer(api_key=api_key)
        results = analyzer.analyze_multiple_files(files)
        print(f"   分析完成!")
    except Exception as e:
        print(f"错误: {e}", file=sys.stderr)
        sys.exit(1)

    # 生成报告
    print(f"\n📊 生成报告 ({args.format} 格式)...")
    reporter = Reporter()
    report = reporter.generate(results, format=args.format)

    # 输出
    if args.output:
        Path(args.output).write_text(report, encoding="utf-8")
        print(f"✅ 报告已保存到: {args.output}")
    else:
        print("\n" + "=" * 50)
        print(report)

    # 摘要
    severe = results.get("total_severe_issues", 0)
    warnings = results.get("total_warnings", 0)
    print(f"\n📈 审查摘要:")
    print(f"   严重问题: {severe}")
    print(f"   警告: {warnings}")
    print(f"   文件数: {results.get('total_files', 0)}")


if __name__ == "__main__":
    main()

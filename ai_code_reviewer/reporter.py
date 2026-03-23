from typing import Dict, List
import json
from datetime import datetime


class Reporter:
    def __init__(self):
        """初始化报告生成器"""

    def generate(self, analysis_result: Dict, format: str = "markdown") -> str:
        """
        生成代码审查报告

        Args:
            analysis_result: 分析结果
            output_format: 输出格式 (markdown/json/html)
            output_file: 输出文件名（不含扩展名）

        Returns:
            生成的报告内容
        """
        format_lower = output_format.lower()

        if format_lower == "json":
            return self._generate_json_report(analysis_result)
        elif format_lower == "html":
            return self._generate_html_report(analysis_result)
        elif format_lower == "markdown":
            return self._generate_markdown_report(analysis_result)
        else:
            raise ValueError(f"不支持的输出格式: {output_format}")

    def _generate_json_report(self, analysis_result: Dict) -> str:
        """生成 JSON 格式报告"""
        return json.dumps(analysis_result, indent=2, ensure_ascii=False)

    def _generate_markdown_report(self, analysis_result: Dict) -> str:
        """生成 Markdown 格式报告"""
        lines = []
        lines.append(f"# 代码审查报告")
        lines.append(f"")
        lines.append(f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        lines.append(f"")
        lines.append(f"---")
        lines.append(f"")
        lines.append(f"## 总体统计")
        lines.append(f"")
        lines.append(f"- **审查文件数**: {analysis_result.get('total_files', 0)}")
        lines.append(f"- **严重问题**: {analysis_result.get('total_severe_issues', 0)}")
        lines.append(f"- **警告问题**: {analysis_result.get('total_warnings', 0)}")
        lines.append(f"")
        lines.append(f"---")
        lines.append(f"")
        lines.append(f"## 详细分析")

        results = analysis_result.get('results', [])
        for file_result in results:
            file_path = file_result.get('file', '未知文件')
            analysis = file_result.get('analysis', {})

            lines.append(f"### {file_path}")
            lines.append(f"")

            # 总体评价
            overall = analysis.get('overall_rating', '未知')
            lines.append(f"#### 总体评价")
            lines.append(f"")
            lines.append(f"**{overall}**")
            lines.append(f"")

            # 严重问题
            severe_issues = analysis.get('severe_issues', [])
            if severe_issues:
                lines.append(f"#### 严重问题")
                lines.append(f"")
                for issue in severe_issues:
                    lines.append(f"- **{issue.get('type', '问题')}:** {issue.get('description', '描述缺失')}")
                    lines.append(f"  - 位置: {issue.get('location', '未知')}")
                    lines.append(f"  - 建议: {issue.get('suggestion', '无')}")
                    lines.append(f"")

            # 警告问题
            warnings = analysis.get('warnings', [])
            if warnings:
                lines.append(f"#### 警告问题")
                lines.append(f"")
                for warning in warnings:
                    lines.append(f"- **{warning.get('type', '警告')}:** {warning.get('description', '描述缺失')}")
                    lines.append(f"  - 位置: {warning.get('location', '未知')}")
                    lines.append(f"  - 建议: {warning.get('suggestion', '无')}")
                    lines.append(f"")

            # 改进建议
            suggestions = analysis.get('suggestions', [])
            if suggestions:
                lines.append(f"#### 改进建议")
                lines.append(f"")
                for suggestion in suggestions:
                    lines.append(f"- {suggestion}")
                lines.append(f"")

            lines.append(f"---")
            lines.append(f"")

        return "\n".join(lines)

    def _generate_html_report(self, analysis_result: Dict) -> str:
        """生成 HTML 格式报告"""
        lines = []
        lines.append("""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>代码审查报告</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
        }
        .container {
            background-color: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
        }
        h1 {
            color: #333;
            border-bottom: 2px solid #007bff;
            padding-bottom: 10px;
        }
        .stats {
            background-color: #e9ecef;
            padding: 20px;
            border-radius: 5px;
            margin: 20px 0;
        }
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 15px;
        }
        .stat-item {
            text-align: center;
            padding: 15px;
            border-radius: 5px;
            color: white;
        }
        .stat-severe {
            background-color: #dc3545;
        }
        .stat-warning {
            background-color: #ffc107;
            color: #333;
        }
        .stat-files {
            background-color: #28a745;
        }
        h2 {
            color: #495057;
            margin-top: 30px;
        }
        .issue {
            background-color: #f8f9fa;
            border-left: 4px solid #dc3545;
            padding: 15px;
            margin: 10px 0;
            border-radius: 0 5px 5px 0;
        }
        .warning {
            border-left-color: #ffc107;
        }
        .suggestion {
            background-color: #e2e6ea;
            border-left-color: #17a2b8;
            padding: 10px;
            margin: 5px 0;
            border-radius: 0 3px 3px 0;
        }
        .overall {
            background-color: #d4edda;
            border: 2px solid #28a745;
            padding: 20px;
            border-radius: 5px;
            margin: 20px 0;
            font-size: 1.1em;
            text-align: center;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>代码审查报告</h1>
        <p><strong>生成时间:</strong> """ + datetime.now().strftime('%Y-%m-%d %H:%M:%S') + """</p>
        <hr>
        <div class="stats">
            <h2>总体统计</h2>
            <div class="stats-grid">
                <div class="stat-item stat-files">
                    <h3>""" + str(analysis_result.get('total_files', 0)) + """</h3>
                    <p>审查文件数</p>
                </div>
                <div class="stat-item stat-severe">
                    <h3>""" + str(analysis_result.get('total_severe_issues', 0)) + """</h3>
                    <p>严重问题</p>
                </div>
                <div class="stat-item stat-warning">
                    <h3>""" + str(analysis_result.get('total_warnings', 0)) + """</h3>
                    <p>警告问题</p>
                </div>
            </div>
        </div>
        <div class="overall">
            <h2>总体评价</h2>
            <p>""" + analysis_result.get('results', [{}])[0].get('analysis', {}).get('overall_rating', '未知') if analysis_result.get('results') else '未知' + """</p>
        </div>
        <h2>详细分析</h2>
""")

        results = analysis_result.get('results', [])
        for file_result in results:
            file_path = file_result.get('file', '未知文件')
            analysis = file_result.get('analysis', {})

            lines.append(f'        <h3>{file_path}</h3>\n')

            # 总体评价
            overall = analysis.get('overall_rating', '未知')
            lines.append(f"""        <div class="overall">
            <p>总体评价: {overall}</p>
        </div>""")

            # 严重问题
            severe_issues = analysis.get('severe_issues', [])
            if severe_issues:
                lines.append(f'        <h4>严重问题</h4>\n')
                for issue in severe_issues:
                    lines.append(f"""        <div class="issue">
            <strong>{issue.get('type', '问题')}:</strong> {issue.get('description', '描述缺失')}<br>
            <small>位置: {issue.get('location', '未知')}</small><br>
            建议: {issue.get('suggestion', '无')}
        </div>""")

            # 警告问题
            warnings = analysis.get('warnings', [])
            if warnings:
                lines.append(f'        <h4>警告问题</h4>\n')
                for warning in warnings:
                    lines.append(f"""        <div class="issue warning">
            <strong>{warning.get('type', '警告')}:</strong> {warning.get('description', '描述缺失')}<br>
            <small>位置: {warning.get('location', '未知')}</small><br>
            建议: {warning.get('suggestion', '无')}
        </div>""")

            # 改进建议
            suggestions = analysis.get('suggestions', [])
            if suggestions:
                lines.append(f'        <h4>改进建议</h4>\n')
                for suggestion in suggestions:
                    lines.append(f'        <div class="suggestion">{suggestion}</div>')

        lines.append(f"""
    </div>
</body>
</html>""")

        return "\n".join(lines)

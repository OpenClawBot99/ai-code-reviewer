import os
import json
from typing import List, Dict, Optional
import zhipuai
from pygments import highlight
from pygments.lexers import guess_lexer
from pygments.formatters import HtmlFormatter, TerminalFormatter


class AIAnalyzer:
    def __init__(self, api_key: Optional[str] = None):
        """
        初始化 AI 分析器

        Args:
            api_key: ZhipuAI API 密钥，如果不提供则从环境变量 ZHIPUAI_API_KEY 读取
        """
        self.api_key = api_key or os.getenv("ZHIPUAI_API_KEY")
        if not self.api_key:
            raise ValueError("ZhipuAI API key is required. Set ZHIPUAI_API_KEY environment variable or pass it explicitly.")

        zhipuai.api_key = self.api_key
        self.client = zhipuai.ZhipuAI()

    def analyze_code(self, code_content: str, language: str = "python") -> Dict:
        """
        使用 GLM-4.5 分析代码

        Args:
            code_content: 代码内容
            language: 代码语言

        Returns:
            分析结果字典
        """
        prompt = self._build_prompt(code_content, language)

        try:
            response = self.client.chat.completions.create(
                model="glm-4-flash",
                messages=[
                    {"role": "system", "content": "你是一个专业的代码审查专家，擅长发现代码中的问题并提供改进建议。"},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                top_p=0.7,
                max_tokens=4000
            )

            result_text = response.choices[0].message.content
            return self._parse_analysis_result(result_text)

        except Exception as e:
            raise RuntimeError(f"AI 分析失败: {str(e)}")

    def _build_prompt(self, code_content: str, language: str) -> str:
        """构建提示词"""
        return f"""请对以下 {language} 代码进行详细的代码审查，分析以下方面：
1. 代码质量和最佳实践
2. 安全问题（SQL注入、XSS、敏感信息泄露等）
3. 性能问题
4. 代码风格和可读性
5. 潜在的 Bug 和异常情况

代码内容：
```{language}
{code_content}
```

请以中文输出审查结果，格式如下：
- 严重问题（必须修复）
- 警告问题（建议修复）
- 改进建议
- 总体评价

不要包含 markdown 格式，直接返回 JSON 格式的分析结果。"""

    def _parse_analysis_result(self, result_text: str) -> Dict:
        """解析 AI 返回的分析结果"""
        try:
            return json.loads(result_text)
        except json.JSONDecodeError:
            return {
                "analysis": result_text,
                "severe_issues": [],
                "warnings": [],
                "suggestions": [],
                "overall_rating": "未知"
            }

    def analyze_multiple_files(self, files: List[Dict[str, str]], language: str = "python") -> Dict:
        """
        分析多个文件

        Args:
            files: 文件列表，每个元素是 {"path": str, "content": str}
            language: 代码语言

        Returns:
            批量分析结果
        """
        results = []
        total_severe = 0
        total_warnings = 0

        for file_info in files:
            path = file_info["path"]
            content = file_info["content"]

            result = self.analyze_code(content, language)

            results.append({
                "file": path,
                "analysis": result
            })

            total_severe += len(result.get("severe_issues", []))
            total_warnings += len(result.get("warnings", []))

        return {
            "total_files": len(files),
            "total_severe_issues": total_severe,
            "total_warnings": total_warnings,
            "results": results
        }

    def highlight_code(self, code: str, language: str = "python") -> str:
        """高亮显示代码"""
        try:
            lexer = guess_lexer(language)
        except:
            lexer = None

        html_formatter = HtmlFormatter(style="monokai", linenos=True)
        terminal_formatter = TerminalFormatter()

        html = highlight(code, lexer, html_formatter)
        terminal = highlight(code, lexer, terminal_formatter)

        return {
            "html": html,
            "terminal": terminal
        }

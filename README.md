# 🤖 AI Code Reviewer

使用 **GLM-4.5** 智能审查代码质量的命令行工具。自动发现代码中的问题、安全漏洞和性能瓶颈。

## ✨ 功能特性

- 🔍 **智能代码分析** - 基于 GLM-4.5 的深度代码审查
- 🌐 **多源支持** - 支持 GitHub、GitLab 仓库和本地代码
- 📊 **多格式输出** - JSON / HTML / Markdown / Terminal
- 🔒 **安全检测** - SQL注入、XSS、敏感信息泄露等
- ⚡ **批量处理** - 自动扫描多个文件

## 📦 安装

```bash
# 从源码安装
pip install .

# 或直接安装依赖
pip install zhipuai requests pygments
```

## 🔑 获取 API 密钥

1. 访问 [智谱AI开放平台](https://open.bigmodel.cn/)
2. 注册并获取 API 密钥
3. 设置环境变量:
   ```bash
   export ZHIPUAI_API_KEY=your_api_key_here  # Linux/Mac
   set ZHIPUAI_API_KEY=your_api_key_here    # Windows
   ```

## 🚀 使用方法

### 审查本地代码

```bash
ai-code-reviewer ./my_project
```

### 审查 GitHub 仓库

```bash
ai-code-reviewer https://github.com/user/repo
```

### 输出 JSON 格式

```bash
ai-code-reviewer ./my_project --format json --output report.json
```

### 指定代码语言

```bash
ai-code-reviewer ./my_project --language python
```

## 📋 审查维度

| 维度 | 说明 |
|------|------|
| 🔴 严重问题 | 必须修复的安全漏洞和致命错误 |
| 🟡 警告 | 建议修复的性能和最佳实践问题 |
| 💡 改进建议 | 提升代码质量的建议 |
| ⭐ 总体评价 | 代码整体质量评分 |

## 🛠️ API 调用

```python
from ai_code_reviewer import AIAnalyzer

analyzer = AIAnalyzer(api_key="your_api_key")
result = analyzer.analyze_code("print('hello')", language="python")
print(result)
```

## 📄 许可证

MIT License

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

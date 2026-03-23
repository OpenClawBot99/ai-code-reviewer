import os
import re
import tempfile
import shutil
from typing import List, Dict, Optional
from pathlib import Path


class CodeParser:
    def __init__(self):
        """初始化代码解析器"""

    def parse_source(self, source: str) -> List[Dict[str, str]]:
        """
        解析代码源

        Args:
            source: 代码源（GitHub/GitLab URL 或本地路径）

        Returns:
            文件列表，每个元素是 {"path": str, "content": str}

        Raises:
            ValueError: 不支持的源类型
        """
        if self._is_github_url(source):
            return self._parse_github(source)
        elif self._is_gitlab_url(source):
            return self._parse_gitlab(source)
        elif os.path.exists(source):
            return self._parse_local(source)
        else:
            raise ValueError(f"不支持的代码源: {source}")

    def _is_github_url(self, url: str) -> bool:
        """检查是否是 GitHub URL"""
        return re.match(r'^https?://github\.com/', url) is not None

    def _is_gitlab_url(self, url: str) -> bool:
        """检查是否是 GitLab URL"""
        return re.match(r'^https?://gitlab\.com/', url) is not None

    def _parse_github(self, url: str) -> List[Dict[str, str]]:
        """
        解析 GitHub 仓库

        Args:
            url: GitHub 仓库 URL

        Returns:
            文件列表
        """
        try:
            import requests

            repo_match = re.search(r"github\.com/([^/]+)/([^/]+)(?:\.git)?$", url)
            if not repo_match:
                raise ValueError("无法解析 GitHub URL")

            owner = repo_match.group(1)
            repo = repo_match.group(2)

            api_url = f"https://api.github.com/repos/{owner}/{repo}/git/trees/HEAD?recursive=1"
            headers = {
                "Accept": "application/vnd.github.v3+json"
            }

            response = requests.get(api_url, headers=headers)

            if response.status_code != 200:
                raise RuntimeError(f"GitHub API 请求失败: {response.status_code}")

            data = response.json()

            if "truncated" in data:
                raise RuntimeError("仓库太大，无法完整解析")

            files = []
            for item in data.get("tree", []):
                if item.get("type") == "blob" and item.get("path", "").endswith(('.py', '.js', '.ts', '.java', '.cpp', '.c', '.go', '.rs', '.php', '.html', '.css', '.json')):

                    file_url = f"https://raw.githubusercontent.com/{owner}/{repo}/HEAD/{item['path']}"
                    file_response = requests.get(file_url)

                    if file_response.status_code == 200:
                        files.append({
                            "path": item["path"],
                            "content": file_response.text
                        })

            return files

        except ImportError:
            raise RuntimeError("需要安装 requests 库: pip install requests")
        except Exception as e:
            raise RuntimeError(f"解析 GitHub 仓库失败: {str(e)}")

    def _parse_gitlab(self, url: str) -> List[Dict[str, str]]:
        """
        解析 GitLab 仓库

        Args:
            url: GitLab 仓库 URL

        Returns:
            文件列表
        """
        try:
            import requests

            repo_match = re.match(r"gitlab\.com/([^/]+)/([^/]+)(?:\.git)?$", url)
            if not repo_match:
                raise ValueError("无法解析 GitLab URL")

            owner = repo_match.group(1)
            repo = repo_match.group(2)

            api_url = f"https://gitlab.com/api/v4/projects/{owner}%2F{repo}/repository/tree"
            headers = {
                "PRIVATE-TOKEN": os.getenv("GITLAB_TOKEN", "")
            }

            response = requests.get(api_url, headers=headers, params={"recursive": "true"})

            if response.status_code != 200:
                raise RuntimeError(f"GitLab API 请求失败: {response.status_code}")

            data = response.json()

            files = []
            for item in data:
                if item.get("type") == "blob" and item.get("file_path", "").endswith(('.py', '.js', '.ts', '.java', '.cpp', '.c', '.go', '.rs', '.php', '.html', '.css', '.json')):

                    file_url = f"https://gitlab.com/{owner}/{repo}/-/raw/main/{item['file_path']}"
                    file_response = requests.get(file_url)

                    if file_response.status_code == 200:
                        files.append({
                            "path": item["file_path"],
                            "content": file_response.text
                        })

            return files

        except ImportError:
            raise RuntimeError("需要安装 requests 库: pip install requests")
        except Exception as e:
            raise RuntimeError(f"解析 GitLab 仓库失败: {str(e)}")

    def _parse_local(self, path: str) -> List[Dict[str, str]]:
        """
        解析本地代码目录

        Args:
            path: 本地代码路径

        Returns:
            文件列表
        """
        code_extensions = ('.py', '.js', '.ts', '.java', '.cpp', '.c', '.go', '.rs', '.php', '.html', '.css', '.json')

        files = []
        root_path = Path(path).resolve()

        for file_path in root_path.rglob("*"):
            if file_path.is_file() and file_path.suffix.lower() in code_extensions:
                try:
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()

                    files.append({
                        "path": str(file_path.relative_to(root_path)),
                        "content": content
                    })
                except Exception as e:
                    print(f"警告: 无法读取文件 {file_path}: {str(e)}")

        return files

    def detect_language(self, file_path: str) -> str:
        """
        根据文件路径检测代码语言

        Args:
            file_path: 文件路径

        Returns:
            代码语言
        """
        ext_map = {
            '.py': 'python',
            '.js': 'javascript',
            '.ts': 'typescript',
            '.java': 'java',
            '.cpp': 'cpp',
            '.c': 'c',
            '.go': 'go',
            '.rs': 'rust',
            '.php': 'php',
            '.html': 'html',
            '.css': 'css',
            '.json': 'json'
        }

        ext = Path(file_path).suffix.lower()
        return ext_map.get(ext, 'text')

from setuptools import setup, find_packages

setup(
    name="ai-code-reviewer",
    version="0.1.0",
    description="使用 GLM-4.5 智能审查代码质量的 CLI 工具",
    long_description=open("README.md", "r", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    author="Lisa",
    author_email="lisa@openclaw.ai",
    url="https://github.com/OpenClawBot99/ai-code-reviewer",
    packages=find_packages(),
    python_requires=">=3.9",
    install_requires=[
        "zhipuai>=2.0.0",
        "requests>=2.31.0",
        "pygments>=2.17.0",
    ],
    entry_points={
        "console_scripts": [
            "ai-code-reviewer=ai_code_reviewer.main:main",
        ],
    },
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    license="MIT",
)

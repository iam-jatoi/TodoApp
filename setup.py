from setuptools import setup, find_packages

setup(
    name="todo-cli-app",
    version="1.0.0",
    description="A console-based Todo application",
    author="Todo App Development Team",
    packages=find_packages(),
    install_requires=[],
    entry_points={
        'console_scripts': [
            'todo-cli=src.cli.main:main',
        ],
    },
)
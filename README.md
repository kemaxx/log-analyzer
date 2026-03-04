# High-Performance Log Parser 🚀

A robust, memory-efficient Python package for streaming, parsing, and analyzing massive log files. 

Unlike naive parsers that load entire files into RAM, this tool utilizes generator-based streaming to achieve **O(1) memory usage** and **O(N) time complexity**. It is built with a strict separation of concerns, making it equally powerful as a standalone CLI tool or an importable library.

## ✨ Features

* **Memory-Efficient Streaming:** Safely process log files of any size (even larger than your available RAM) using lazy evaluation.
* **Intelligent Aggregation:** Automatically extracts error counts, warning counts, hourly distribution trends, and top recurring errors.
* **Clean Architecture:** Fully decoupled I/O, business logic, and presentation layers for high maintainability.
* **Flexible CLI:** Built-in command-line interface with customizable reporting.

## 🏗️ Architecture

The codebase follows a modular design to ensure high testability and scalability:
* `parser.py`: The I/O layer. Handles safe file streaming and text-to-dictionary transformation.
* `analyzer.py`: The core business logic. Aggregates data in a single pass without knowing about the file system.
* `cli.py`: The presentation layer. Handles user input via `argparse` and formats the output.

## 💻 CLI Usage

You can run the parser directly from your terminal. It requires a target file and a specific report type.

**Get a high-level summary (Total lines, Errors, Warnings):**
```bash
python -m main.py production.log --report summary
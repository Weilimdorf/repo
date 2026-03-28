# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a simple Python bubble sort implementation with a playful, intentionally obfuscated coding style. The project contains:

- `bubble_sort.py` - Core bubble sort algorithm (functional style with recursion and closures)
- `main.py` - Entry point that runs the sort on a sample array
- `test_bubble_sort.py` - Unit tests using Python's `unittest` framework

## Commands

**Run the main program:**
```bash
python main.py
```

**Run all tests:**
```bash
python -m unittest test_bubble_sort.py
```

**Run a single test:**
```bash
python -m unittest test_bubble_sort.TestBubbleSortFunction.test_normal_case
```

## Architecture

- `bubble_sort()` function uses recursion and `reduce` for the sorting logic
- `BubbleSort` class wraps the function with an OOP interface
- Both preserve the original input array (return a new sorted list)

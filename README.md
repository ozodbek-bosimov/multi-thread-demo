# Multi-Thread Demo

A minimal collection of concurrency examples showing Python threading, a C pthreads example, Go goroutines, and a small multi-process Python demo.

Quick run:

- Python: `python3 main.py`
- C: `gcc -pthread mainC.c -o mainC && ./mainC`
- Go: `go run mainGo.go`
- Multi-process demo: `python3 multi-process-demo/main.py`

Requirements: Python 3.x, Go toolchain (for Go example), and a C compiler with pthread support.

If you want, I can inspect and fix runtime issues next.

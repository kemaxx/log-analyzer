"""
High-Performance Log Parser
===========================

A memory-efficient package for streaming, parsing, and analyzing large log files.

This package separates concerns into distinct modules (I/O, analysis, and presentation) 
while exposing a clean, unified public API. It is designed to handle massive files 
without exhausting system RAM.

Basic Usage (Full Pipeline):
    >>> from log_parser import analyze, print_report
    >>> 
    >>> # Analyze a log file (handles streaming and parsing internally)
    >>> stats = analyze('production.log')
    >>> 
    >>> # Output the results
    >>> print_report(stats, report_type='summary')

Advanced Usage (Custom Pipelines):
    >>> from log_parser import stream_lines, parse_line
    >>>
    >>> # Build your own custom processor line-by-line
    >>> for line in stream_lines('production.log'):
    ...     parsed = parse_line(line)
    ...     if parsed and parsed['level'] == 'CRITICAL':
    ...         trigger_alert(parsed)

"""

from .parser import stream_lines, parse_line
from .analyzer import analyze
from .cli import print_report

__version__ = "1.0.0"

__all__ = ["stream_lines", "parse_line", "analyze", "print_report"]
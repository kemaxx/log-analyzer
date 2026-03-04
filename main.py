import argparse
from log_analyzer.analyzer import analyze
from log_analyzer.cli import print_report
import time
# Argument Parsing
parser = argparse.ArgumentParser(description="High-Performance Log Parser")
parser.add_argument("file", help="Path to the log file")
parser.add_argument("--report", choices=['summary', 'top-errors', 'hourly-trend'], required=True)
parser.add_argument("--limit", type=int, default=10, help="Limit for top errors")

args = parser.parse_args()

# Execution
import time
start_time = time.time()
try:

    result = analyze(args.file)
    print_report(result, args.report, args.limit)
except FileNotFoundError:
    print("File not found")
    
    
end_time = time.time()
print(f"\nTime Elapsed: {end_time - start_time:.2f} seconds")

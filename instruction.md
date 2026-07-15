# Log Report

There is an Apache-style access log at `/app/access.log` in the working directory.

Parse the log and write a JSON summary report to `/app/report.json` with exactly these three fields:

- `total_requests` (integer): the total number of log lines (requests) in the file.
- `unique_ips` (integer): the number of distinct client IP addresses that made requests.
- `top_path` (string): the request path (e.g. `/index.html`) that appears most often across all requests.

## Success criteria

Your solution is correct if and only if:

1. `/app/report.json` exists and contains valid JSON.
2. `total_requests` equals the number of requests (lines) in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IP addresses in `/app/access.log`.
4. `top_path` equals the single most frequently requested path in `/app/access.log`.

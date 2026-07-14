There is an Apache-style access log at `/app/access.log`.

Parse the log and write a JSON summary report to `/app/report.json` with exactly
these three fields:

- `total_requests` — the total number of request lines in `/app/access.log`.
- `unique_ips` — the number of distinct client IP addresses in `/app/access.log`.
- `top_path` — the single request path (e.g. `/index.html`) that appears most
  often across all requests in `/app/access.log`.

Success criteria:

1. `/app/report.json` exists and contains a single valid JSON object.
2. `total_requests` equals the number of request lines in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IPs in `/app/access.log`.
4. `top_path` equals the most frequently requested path in `/app/access.log`.
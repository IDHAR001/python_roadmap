import re
from collections import Counter
from dataclasses import dataclass


@dataclass
class LogEntry:
    client_ip: str
    timestamp: str
    method: str
    path: str
    http_version: str
    status_code: int
    response_size: int


LOG_PATTERN = re.compile(
    r"^(?P<client_ip>\S+)\s+\S+\s+\S+\s+\[(?P<timestamp>[^\]]+)\]\s+\"(?P<method>\S+)\s+(?P<path>\S+)\s+(?P<http_version>\S+)\"\s+(?P<status_code>\d{3})\s+(?P<response_size>\d+)$"
)


def parse_line(line):
    line = line.strip()
    m = LOG_PATTERN.match(line)
    if m:
        return LogEntry(
            client_ip=m.group("client_ip"),
            timestamp=m.group("timestamp"),
            method=m.group("method"),
            path=m.group("path"),
            http_version=m.group("http_version"),
            status_code=int(m.group("status_code")),
            response_size=int(m.group("response_size")),
        )
    return None


def parse_logs(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            parsed_line = parse_line(line)
            yield parsed_line


def analyze_logs(file_path, top_n=5):
    status_counts = Counter()
    method_counts = Counter()
    ip_counts = Counter()
    path_counts = Counter()

    total_lines = 0
    valid_requests = 0
    invalid_requests = 0
    err_4xx = 0
    err_5xx = 0
    total_response_size = 0
    for entry in parse_logs(file_path):
        total_lines += 1
        if entry:
            valid_requests += 1
            total_response_size += entry.response_size
            if 400 <= entry.status_code <= 499:
                err_4xx += 1
            if 500 <= entry.status_code <= 599:
                err_5xx += 1
            status_counts[entry.status_code] += 1
            method_counts[entry.method] += 1
            ip_counts[entry.client_ip] += 1
            path_counts[entry.path] += 1
        else:
            invalid_requests += 1
    return {
        "total_lines": total_lines,
        "valid_requests": valid_requests,
        "invalid_requests": invalid_requests,
        "err_4xx": err_4xx,
        "err_4xx_rate": err_4xx / valid_requests if valid_requests > 0 else 0.0,
        "err_5xx_rate": err_5xx / valid_requests if valid_requests > 0 else 0.0,
        "err_5xx": err_5xx,
        "total_response_size": total_response_size,
        "top_ips": ip_counts.most_common(top_n),
        "top_paths": path_counts.most_common(top_n),
        "unique_ips": len(ip_counts),
        "status_counts": dict(status_counts),
        "method_counts": dict(method_counts),
    }


if __name__ == "__main__":
    print(analyze_logs("access.log", 5))

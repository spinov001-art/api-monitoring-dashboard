"""API Monitoring Dashboard — uptime, latency, error tracking."""
import json
import time
import statistics
import urllib.request
from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class EndpointStats:
    url: str
    checks: int = 0
    successes: int = 0
    latencies: list = field(default_factory=list)
    errors: list = field(default_factory=list)
    last_status: str = "UNKNOWN"

    @property
    def uptime(self) -> float:
        return (self.successes / max(self.checks, 1)) * 100

    @property
    def p50(self) -> float:
        return statistics.median(self.latencies) if self.latencies else 0

    @property
    def p95(self) -> float:
        if not self.latencies:
            return 0
        sorted_l = sorted(self.latencies)
        idx = int(len(sorted_l) * 0.95)
        return sorted_l[min(idx, len(sorted_l) - 1)]

class APIMonitor:
    def __init__(self, urls: list[str], timeout: int = 10):
        self.stats = {url: EndpointStats(url=url) for url in urls}
        self.timeout = timeout

    def check(self, url: str) -> dict:
        stat = self.stats[url]
        stat.checks += 1
        start = time.time()
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "APIMonitor/1.0"})
            resp = urllib.request.urlopen(req, timeout=self.timeout)
            latency = (time.time() - start) * 1000
            stat.successes += 1
            stat.latencies.append(latency)
            stat.latencies = stat.latencies[-1000:]  # keep last 1000
            stat.last_status = "UP"
            return {"url": url, "status": resp.status, "latency_ms": round(latency, 1), "ok": True}
        except Exception as e:
            stat.errors.append({"time": datetime.now().isoformat(), "error": str(e)})
            stat.errors = stat.errors[-100:]
            stat.last_status = "DOWN"
            return {"url": url, "status": 0, "error": str(e), "ok": False}

    def check_all(self) -> list[dict]:
        return [self.check(url) for url in self.stats]

    def dashboard(self) -> str:
        lines = [f"API Monitor — {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", "-" * 70]
        lines.append(f"{'Endpoint':<30} {'Status':<8} {'p50':>8} {'p95':>8} {'Uptime':>8}")
        lines.append("-" * 70)
        for url, s in self.stats.items():
            host = url.split("//")[-1].split("/")[0][:28]
            status = "UP" if s.last_status == "UP" else "DOWN"
            p50 = f"{s.p50:.0f}ms" if s.latencies else "--"
            p95 = f"{s.p95:.0f}ms" if s.latencies else "--"
            lines.append(f"{host:<30} {status:<8} {p50:>8} {p95:>8} {s.uptime:>7.1f}%")
        return "\n".join(lines)

    def to_json(self) -> str:
        return json.dumps({url: {"uptime": s.uptime, "p50": s.p50, "p95": s.p95,
            "checks": s.checks, "status": s.last_status} for url, s in self.stats.items()}, indent=2)

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--urls", default="https://api.github.com,https://example.com")
    parser.add_argument("--interval", type=int, default=30)
    parser.add_argument("--once", action="store_true")
    args = parser.parse_args()

    urls = [u.strip() for u in args.urls.split(",")]
    monitor = APIMonitor(urls)
    monitor.check_all()
    print(monitor.dashboard())
    if not args.once:
        print(f"\nRefreshing every {args.interval}s... (Ctrl+C to stop)")
        while True:
            time.sleep(args.interval)
            monitor.check_all()
            print("\033[2J\033[H" + monitor.dashboard())

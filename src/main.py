from __future__ import annotations
import asyncio, time, requests
from apify import Actor

SEC_HEADERS = ["strict-transport-security", "content-security-policy", "x-frame-options", "x-content-type-options", "referrer-policy"]

async def main() -> None:
    async with Actor:
        inp = await Actor.get_input() or {}
        urls = inp.get("targetUrls") or ["https://edgeandpower-alt.github.io/smart-calc-hub/"]
        for u in urls:
            tu = u["url"] if isinstance(u, dict) else str(u)
            t0 = time.perf_counter()
            try:
                r = requests.get(tu, headers={"User-Agent": "SmartCalcSecAuditor/1.0"}, timeout=15)
                ms = round((time.perf_counter() - t0) * 1000, 1)
                hdrs = {k.lower(): v for k, v in r.headers.items()}
                present = [h for h in SEC_HEADERS if h in hdrs]
                missing = [h for h in SEC_HEADERS if h not in hdrs]
                await Actor.push_data({
                    "url": tu,
                    "http_status": r.status_code,
                    "ttfb_ms": ms,
                    "security_score": len(present) * 20,
                    "headers_present": present,
                    "headers_missing": missing,
                })
            except Exception as exc:
                await Actor.push_data({"url": tu, "error": str(exc)})

if __name__ == "__main__":
    asyncio.run(main())

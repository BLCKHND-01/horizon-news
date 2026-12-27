"""Use Horizon's native collection stage, then export a small public news index.

This cloud component deliberately performs no AI calls and reads no OAuth tokens.
ChatGPT's scheduled task supplies the final analysis and notification.
"""
import argparse
import asyncio
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

async def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--horizon", required=True)
    parser.add_argument("--output", default="public")
    args = parser.parse_args()
    root = Path(args.horizon).resolve()
    sys.path.insert(0, str(root))
    from src.mcp.service import HorizonPipelineService
    service = HorizonPipelineService(runs_root=root / "data/cloud-fetch-runs")
    result = await service.fetch_items(hours=24, horizon_path=str(root), config_path=str(root / "data/config.json"), sources=["rss"])
    if result["fetch_status"] == "failure":
        raise RuntimeError("All news sources failed; do not replace the previous public index.")
    raw = service.get_run_stage(result["run_id"], "raw", max_items=500)["items"]
    groups = {"ai-tech": [], "major-news": []}
    for row in sorted(raw, key=lambda x: x["published_at"], reverse=True):
        category = row.get("metadata", {}).get("category", "")
        group = "ai-tech" if category in {"ai-news", "ai-tools", "tech"} else "major-news"
        if len(groups[group]) >= 50:
            continue
        # Do not export article bodies, local paths, account data, or model state.
        groups[group].append({"title": row["title"], "url": row["url"], "source": row.get("metadata", {}).get("feed_name", ""), "published_at": row["published_at"]})
    now = datetime.now(timezone.utc)
    payload = {"generated_at": now.isoformat(), "lookback_hours": 24, "fetch_status": result["fetch_status"], "source_counts": result["source_counts"], "groups": groups}
    output = Path(args.output)
    output.mkdir(parents=True, exist_ok=True)
    (output / "latest.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = ["# Horizon 新闻候选索引", "", f"抓取时间（UTC）：{now.isoformat()}", "范围：过去24小时。以下仅为候选标题，不是已核实的新闻总结。", ""]
    for key, title in [("ai-tech", "科技与AI"), ("major-news", "国内外要闻")]:
        lines += [f"## {title}", ""]
        for row in groups[key]:
            safe_title = re.sub(r"[\r\n\[\]]", " ", row["title"])
            lines.append(f"- [{safe_title}]({row['url']}) — {row['source']} · {row['published_at']}")
        lines.append("")
    (output / "latest.md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({"fetch_status": result["fetch_status"], "exported": sum(map(len,groups.values())), "output": str(output)}, ensure_ascii=False))

if __name__ == "__main__":
    asyncio.run(main())

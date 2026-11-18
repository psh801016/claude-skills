# -*- coding: utf-8 -*-
"""사진 크롭 → 심리스 알베도 원본(개인 GPT = codex exec, 순차). 생성 지시가 있을 때만 쓴다(미디어 생성 가드).
사용: python tex_gen.py <table.json> <출력폴더>
  table.json = {"carpet": {"src": "크롭.png", "body": "Surface: ... The tile shows about 1.0 m x 1.0 m ..."}, ...}  (src 는 table.json 기준 상대경로 가능)
결과 <출력>/raw_<이름>.png (1254px 정사각). 끝 줄 TEX_GEN_OK / TEX_GEN_FAIL
배경(2026-11-18 aT 5층): models_cache 1순위(gpt-6.2-sol)가 ChatGPT 계정에서 model_not_found → 목록의 -sol 을 높은 판부터, 거부되면 다음 판.
  codex 가 저장을 못 하면 세션 폴더(~/.codex/generated_images/<세션>)에서 회수."""
import json, re, shutil, subprocess, sys
from pathlib import Path

HEAD = ("Generate ONE image with the image generation tool. Use the ATTACHED reference image as the exact source for colour and material and transform THAT SAME surface - "
        "do not invent, redesign or re-imagine. Change ONLY: (1) DELIGHT - remove all shadows, highlights, reflections and directional lighting, perfectly even brightness "
        "from edge to edge and corner to corner, no vignette; (2) RECTIFY to a straight top-down orthographic flat view; (3) make all four edges seamlessly tileable. "
        "Square 1:1 albedo/base-colour texture map for 3D rendering. ")
TAIL = (" Introduce natural irregular multi-scale variation across the whole tile - subtle drift in tone and value, varied feature placement, uneven micro-roughness - "
        "so that at 3x3 tiling no periodicity, banding, checkerboard rhythm or mirrored symmetry is perceivable. Do NOT mirror or flip edges, do NOT place any single dominant landmark feature. "
        "No text, no logos, no objects, no furniture, no borders, no frame, no perspective. Save the PNG to exactly this path: %s")


def models():
    M = json.loads((Path.home() / ".codex" / "models_cache.json").read_text(encoding="utf-8")); M = M.get("models", M)
    return sorted((x["slug"] for x in M if x.get("visibility") == "list" and x["slug"].endswith("-sol")),
                  key=lambda s: [int(n) for n in re.findall(r"\d+", s)], reverse=True)


def gen(src, body, out):
    prompt = HEAD + body + TAIL % str(out).replace("\\", "/")
    out.with_suffix(".prompt.txt").write_text(prompt, encoding="utf-8")
    m, log = "", ""
    for m in models():
        r = subprocess.run(["codex", "exec", "-m", m, "--skip-git-repo-check", "-i", str(src), "-"], input=prompt, text=True, encoding="utf-8", capture_output=True, shell=True)
        log = (r.stdout or "") + (r.stderr or "")
        if "model_not_found" not in log: break
    out.with_suffix(".log.txt").write_text(log, encoding="utf-8")
    if not out.exists():
        s = re.search(r"session id:\s*([0-9a-f-]+)", log)
        d = Path.home() / ".codex" / "generated_images" / (s.group(1) if s else "_none_")
        p = sorted(d.glob("*.png"), key=lambda f: f.stat().st_mtime) if d.exists() else []
        if p: shutil.copy2(p[-1], out)
    return m, out.exists()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    T = json.load(open(sys.argv[1], encoding="utf-8")); O = Path(sys.argv[2]); O.mkdir(parents=True, exist_ok=True)
    base = Path(sys.argv[1]).resolve().parent; ok = True
    for k, v in T.items():
        out = O / ("raw_%s.png" % k)
        if out.exists(): print(k, "있음, 건너뜀"); continue
        m, good = gen((base / v["src"]).resolve(), v["body"], out); print(k, m, "OK" if good else "FAIL"); ok &= good
    print("TEX_GEN_OK" if ok else "TEX_GEN_FAIL"); sys.exit(0 if ok else 1)

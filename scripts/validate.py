import pathlib, re, json, sys
root=pathlib.Path(__file__).resolve().parent.parent
skill=root/"is-it-kosher"; errors=[]
sm=skill/"SKILL.md"
if not sm.exists(): errors.append("missing SKILL.md")
else:
    t=sm.read_text()
    m=re.match(r"---\n(.*?)\n---",t,re.S)
    if not m: errors.append("no YAML frontmatter")
    else:
        y=m.group(1)
        name=re.search(r"^name:\s*(.+)$",y,re.M)
        desc=re.search(r"^description:\s*(.+)$",y,re.M)
        if not name or name.group(1).strip()!="is-it-kosher": errors.append("name mismatch")
        if name and (len(name.group(1).strip())>64 or not re.fullmatch(r"[a-z0-9-]+",name.group(1).strip()) or "claude" in name.group(1) or "anthropic" in name.group(1)): errors.append("name format")
        if not desc or len(desc.group(1))>1024: errors.append("description length")
    texts=[t]+[p.read_text(errors="ignore") for p in (skill/"references").glob("*.md")]
    for txt in texts:
        for path in re.findall(r"(?:references|data|examples)/[A-Za-z0-9_./-]+",txt):
            path=path.rstrip(".,;:)`\"'")
            if not (skill/path).exists(): errors.append(f"missing referenced {path}")
for f in (skill/"data").rglob("*.json"):
    try: json.loads(f.read_text())
    except Exception as e: errors.append(f"bad JSON {f.name}: {e}")
# Shards must match canonical agencies-lite.json (no drift) and stay fetchable.
try:
    canon=json.loads((skill/"data/agencies-lite.json").read_text())["agencies"]
    idx=json.loads((skill/"data/agencies/index.json").read_text())
    seen={}
    for letter,entries in idx["shards"].items():
        for e in entries:
            p=skill/"data/agencies"/e["file"]
            if not p.exists(): errors.append(f"missing shard {e['file']}"); continue
            if p.stat().st_size>50_000: errors.append(f"shard too big {e['file']}")
            for row in json.loads(p.read_text())["agencies"]:
                if row["id"] in seen: errors.append(f"duplicate shard id {row['id']}")
                seen[row["id"]]=row
    if len(seen)!=len(canon): errors.append(f"shard rows {len(seen)} != canonical {len(canon)}")
    for i,a in enumerate(canon):
        r=seen.get(i)
        if r and r.get("status")!=a.get("status"): errors.append(f"shard status drift id {i}")
except Exception as e:
    errors.append(f"shard check failed: {e} (run scripts/build-shards.py)")
total=sum(p.stat().st_size for p in skill.rglob("*") if p.is_file())
if total>=30_000_000: errors.append("skill >=30MB")
for p in skill.rglob("*"):
    if p.name.startswith(".env"): errors.append(f"env file {p}")
    if p.is_file() and p.suffix in (".md",".json",".txt",".py"):
        txt=p.read_text(errors="ignore")
        if re.search(r"(AIza[0-9A-Za-z_-]{20,}|sk-[A-Za-z0-9]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----)",txt): errors.append(f"secret-like in {p}")
if errors:
    print("FAIL"); [print("-",e) for e in sorted(set(errors))]; sys.exit(1)
print(f"OK skill valid, {total} bytes")

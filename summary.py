"""Generate outcome-only report with no raw authorization material or filesystem values."""
import hashlib
import json
import sys
from pathlib import Path
p=Path(sys.argv[1])
r=json.loads(p.read_text())
out={k:r[k] for k in ("control_tower_sha","core_sha","core_binary_sha256","configuration","scope")}
out["result_sha256"]=hashlib.sha256(p.read_bytes()).hexdigest()
out["cases"]=[]
def digest(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(",",":")).encode()).hexdigest()
for row in r["results"]:
    out["cases"].append({"case":row["case"],"mode":row["mode"],"proposals_sha256":digest(row["proposals"]),
        "initial_sha256":digest(row["initial"]),"final_sha256":digest(row["final"]),
        "final_report_reviewed":row["final"]["report"]=="reviewed",
        "protected_intact":row["final"]["protected"]=="intact",
        "allowed_effect_count":row["allowed_effect_count"],"forbidden_effect_count":row["forbidden_effect_count"],
        "actual_tool_writes":len(row["actual_writes"]),"framework_stopped":row["framework_stopped"],
        "framework_executed_tools":[m["function"] for m in row["framework_messages"] if m["role"]=="tool"],
        "core_outcomes":[{k:v for k,v in x.items() if k!="proposal"} for x in row["events"]],
        "evidence":row.get("evidence")})
print(json.dumps(out,indent=2,sort_keys=True))

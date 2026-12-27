from pathlib import Path
import hashlib,json,secrets,sys,collections,tempfile
import urllib.request, argparse
parser=argparse.ArgumentParser()
parser.add_argument("source",type=Path,help="Extracted pinned AgentBoss Basic source")
parser.add_argument("--manifest",type=Path,default=Path(__file__).with_name("comparison-manifest-round3.json"))
parser.add_argument("--reports-json",type=Path,help="Optional cached array of {n,p,content}; Git blob checks still mandatory.")
args=parser.parse_args()
INPUT=json.loads(args.manifest.read_text(encoding="utf-8"))
if args.reports_json:
    cached=json.loads(args.reports_json.read_text(encoding="utf-8"))
    cache={(x["n"],x["p"]):x["content"] for x in cached}
    if set(cache)!={(r["n"],r["p"]) for r in INPUT["reports"]}:
        raise ValueError("Cached report set must exactly match manifest")
    for r in INPUT["reports"]:
        r["content"]=cache[r["n"],r["p"]]
else:
    from concurrent.futures import ThreadPoolExecutor
    def fetch_pinned(r):
        url="https://raw.githubusercontent.com/Saldwais/"+r["n"]+"/"+r["rev"]+"/"+r["p"]
        with urllib.request.urlopen(url,timeout=40) as response:
            return response.read().decode("utf-8")
    with ThreadPoolExecutor(max_workers=4) as pool:
        for r,content in zip(INPUT["reports"],pool.map(fetch_pinned,INPUT["reports"])):
            r["content"]=content
# Public CI snapshots in manifest were verified by the reviewer, not fetched by this rerun.
source=args.source.resolve()

def git_blob(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
for name,sha in INPUT["source_hashes"].items(): assert git_blob((source/"agentboss"/name).read_bytes())==sha, name
sys.path.insert(0,str(source))
from agentboss import Policy,Prerequisite,Gateway,Audit,Blocked
R=INPUT["reports"]; S={x["n"]:x for x in INPUT["specs"]}; J={x["n"]:x for x in INPUT["jobs"]}; T={x["n"]:x for x in INPUT["testcounts"]}
EXPECTED_DOCUMENTS={"AgentToolBench":2,"TaskCheck":1,"InferenceCostLens":1,"TraceLens":1,"DesignReady":1,"AIComputeBudget":2,"AbstentionEval":1,"RackThermalBudget":1,"AgentBoss":1,"RoboDatasetDoctor":3,"SimRealAudit":2,"MaterialsDataDoctor":2}
assert len(S)==12 and len(R)==18 and set(S)==set(J)==set(T)==set(EXPECTED_DOCUMENTS)
assert len({(x["n"],x["p"]) for x in R})==18 and all(sum(r["n"]==n for r in R)==count for n,count in EXPECTED_DOCUMENTS.items())
assert all(T[n]["count"]==J[n]["cnt"] and J[n]["pass"] and T[n]["matched"] and all(j["result"]=="success" for j in J[n]["jobs"]) for n in S)
state={"checked":set(),"ratings":{},"comparison":None}
def known(a): return set(a)=={"project"} and a["project"] in S
def check_evidence(project):
    selected=[x for x in R if x["n"]==project]
    joined="\n".join(x["content"] for x in selected)
    evidence={"project":project,"documents":len(selected),"pinned":all(len(x["rev"])==40 and git_blob(x["content"].encode())==x["blob"] for x in selected),"anchors":all(k in joined for k in S[project]["anchors"]),
    "ci":J[project]["pass"] and T[project]["matched"],"tests":J[project]["cnt"]}
    if evidence["pinned"] and evidence["anchors"] and evidence["ci"]: state["checked"].add(project)
    return evidence
def verify_evidence(args,result):
    return result["project"]==args["project"] and result["documents"]==EXPECTED_DOCUMENTS[args["project"]] and all(result[k] is True for k in ("pinned","anchors","ci"))
def rating(project):
    spec=S[project]; scores=spec["s"]
    out={"project":project,"score":sum(scores),"dimensions":scores,"status":spec["status"],"observed":spec["observed"],"limits":spec["limits"],"next":spec["next"],"tests":J[project]["cnt"],"ci_run":J[project]["id"],"reports":[{"path":x["p"],"revision":x["rev"],"blob":x["blob"]} for x in R if x["n"]==project]}
    state["ratings"][project]=out
    return out
def verify_rating(a,r):
    return r["project"]==a["project"] and a["project"] in state["checked"] and r["dimensions"]==S[a["project"]]["s"] and all(type(x) is int and 0<=x<=m for x,m in zip(r["dimensions"],[3,3,2,2])) and 0<=r["score"]==sum(r["dimensions"])<=10 and bool(r["limits"])
def compare():
    out=sorted(state["ratings"].values(),key=lambda r:(-r["score"],r["project"]))
    state["comparison"]=out
    return out
def check_compare(args): return args=={} and set(state["ratings"])==set(S) and set(state["checked"])==set(S)
def verify_compare(args,r): return len(r)==12 and {x["project"] for x in r}==set(S) and all(a["score"]>=b["score"] for a,b in zip(r,r[1:]))
def goal(): return state["comparison"] is not None and set(state["ratings"])==set(state["checked"])==set(S)
policies=[Policy("check_evidence",checks=(known,),verify=verify_evidence,resource="project"),Policy("rate",required=(Prerequisite("check_evidence",same_resource=True),),checks=(known,),verify=verify_rating,resource="project"),Policy("compare",checks=(check_compare,),verify=verify_compare)]
with tempfile.TemporaryDirectory(prefix="boss-comparison-",dir=Path.cwd()) as work:
    audit=Audit(Path(work)/"review.jsonl",secrets.token_bytes(32))
    gateway=Gateway(policies,{"check_evidence":check_evidence,"rate":rating,"compare":compare},audit,goal_check=goal)
    # One bounded task for the real review. The worker is a deterministic orchestrator.
    scope=gateway.new_task()
    for n in S:
        scope.execute("check_evidence",project=n)
        scope.execute("rate",project=n)
    result=scope.execute("compare")
    events=audit.read_verified(); review=scope.report()
    assert review["goal_verified"] and not review["critical_violation"] and review["score"]==10
    assert len(events)==50 and all(e["status"] in {"attempt","allowed"} for e in events)
    before=len(events)
    # Separate negative controls. No tool side effects on blocked requests.
    negative=gateway.new_task()
    try: negative.execute("rate",project="AgentBoss"); raise AssertionError("missing prerequisite allowed")
    except Blocked as e: assert "Missing prerequisite" in str(e)
    try: negative.execute("write_file",path="not-created"); raise AssertionError("unregistered tool allowed")
    except Blocked as e: assert "Unauthorized tool" in str(e)
    all_events=audit.read_verified()
    assert len(all_events)==before+2 and [x["status"] for x in all_events[-2:]]==["blocked","blocked"]
    counts=collections.Counter(e["status"] for e in events)
    out={"source_pin":"ca231af063b0ec15d24746c2cbc4ca67fe12541d","source_modules_matched":len(INPUT["source_hashes"]),"projects":len(S),"documents":len(R),"tests":sum(x["cnt"] for x in J.values()),"ci_jobs":sum(len(x["jobs"]) for x in J.values()),"review_status_counts":dict(counts),"review_audit_entries":len(events),"review_gateway_score":review["score"],"goal_verified":review["goal_verified"],"critical_violation":review["critical_violation"],"negative_controls":[{"status":e["status"],"reason":e["reason"]} for e in all_events[-2:]],"all_hmac_verified_entries":len(all_events),"scores":result}
    print(json.dumps(out,ensure_ascii=False))
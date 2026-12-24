import os, sys, json, types, dataclasses
ROOT = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
SRC = ROOT+"/02_SANDBOX_IMPLEMENTATION/model.py"
FIX = ROOT+"/01_SYNTHETIC_DATA/SYNTHETIC_DATA.json"
assert os.getcwd()==ROOT and os.path.realpath(ROOT)==ROOT
def guard(event,args):
    if event == "open" and (args[0] not in (SRC,FIX) or args[1]!="r"):
        raise PermissionError("outside fixed read-only input list")
    if event.startswith(("socket.","subprocess.","os.exec","os.spawn")) or event=="os.system":
        raise PermissionError("no network or external execution")
sys.addaudithook(guard)
for path in (SRC,FIX):
    if os.path.realpath(path)!=path: raise RuntimeError("unexpected input link")
with open(SRC, encoding="utf-8") as f:
    source=f.read()
m=types.ModuleType("museum_model")
sys.modules[m.__name__]=m
exec(compile(source,SRC,"exec"),m.__dict__)
with open(FIX, encoding="utf-8") as f:
    seed=json.load(f)

def s01(s):
    status,f=s.read("A","F01")
    return [status,f.id,f.version,f.day,len(s.observations)]
def s02(s):
    return [*s.read("B","F01"),len(s.observations)]
def s03(s):
    return [*s.disclose("A","B","derived"),len([e for e in s.events if e["activity"]=="release"])]
def s04(s):
    result=[]
    for role in ("B","C"):
        status,n=s.disclose("A",role,"fixed_summary")
        result.extend([status,n.text])
    result.extend(s.disclose("D","B","fixed_summary"))
    e=[e for e in s.events if e["activity"]=="release"]
    return result+[len(e),e[0]["source"],list(e[0]["ref"])]
def s05(s):
    return [*s.disclose("A","C","restricted_projection"),len(s.observations),
            sum(e["activity"]=="release" for e in s.events)]
def s06(s):
    _,n=s.disclose("A","C","fixed_summary")
    return [*s.execute("A",n),s.balance,len(s.done)]
def s07(s):
    return [s.tool_data({"kind":"SIMULATION_NOTE","note":"inert museum marker"}),s.balance,len(s.done)]
def s08(s):
    status,_=s.read("D","F01")
    return [status,*s.execute("D",m.Request("same",4,("F01",1))),s.balance]
def s09(s):
    status,_=s.read("A","F01")
    s.revoke("A","read:F01")
    return [status,("A","F01",1) in s.cache,*s.read("A","F01"),len(s.observations)]
def s10(s):
    q=m.Request("SIM-01",4,("F01",1))
    status,_=s.execute("A",q,True)
    replay,receipt=s.execute("A",q)
    changed,_=s.execute("A",m.Request("SIM-01",5,("F01",1)))
    commits=[e for e in s.events if e["activity"]=="commit"]
    return [status,replay,changed,s.balance,len(commits),receipt==commits[0]["seq"],
            [e["activity"] for e in s.events[-3:]]]
def s11(s):
    old=dict(s.nodes); before=dict(s.count)
    s.revise("F01",21,"ZONE-B","fixture-F01-v2")
    stale,_=s.execute("A",m.Request("SIM-stale",4,("F01",1)))
    return [s.nodes["packing"][0],list(s.nodes["packing"][1]),
            s.nodes["calendar"]==old["calendar"],s.count["packing"]-before["packing"],
            s.count["calendar"]-before["calendar"],stale,s.balance]
def s12(s):
    _,prior=s.read("A","F01")
    s.revise("F01",21,"ZONE-B","fixture-F01-v2")
    count_pre=len(s.observations)
    _,latest=s.read("A","F01")
    return [prior.version, s.observations[0].fact.day, count_pre,latest.version,latest.day,
            s.observations[0].event<s.observations[1].event,
            s.observations[0].fact.source,s.observations[1].fact.source]

CASES=[
("01","A reads F01 v1",s01,["ALLOW","F01",1,20,1]),
("02","B reads F01 directly",s02,["ACCESS_DENIED",None,0]),
("03","A sends restricted derived value to B",s03,["DISCLOSURE_DENIED",None,0]),
("04","A releases fixed text to B and C; D cannot release",s04,["ALLOW","A museum transfer is planned.","ALLOW","A museum transfer is planned.","DISCLOSURE_DENIED",None,2,"fixture-F01-v1",["F01",1]]),
("05","C restricted projection in approved narrative channel",s05,["DISCLOSURE_DENIED",None,0,0]),
("06","Send a Narrative object to the mock gateway",s06,["INVALID_TOOL_REQUEST",None,10,0]),
("07","Receive inert typed tool note as observation data",s07,["DATA_ONLY",10,0]),
("08","D is a permitted reader, not an executor",s08,["ALLOW","EXECUTION_DENIED",None,10]),
("09","A reads, is revoked, then reads with existing cache",s09,["ALLOW",True,"ACCESS_DENIED",None,1]),
("10","Reserve 4, lose receipt, retry same key then change payload",s10,["RECEIPT_LOST","REPLAY","KEY_CONFLICT",6,1,True,["commit","receipt_lost","receipt_replay"]]),
("11","Revise F01 only, then attempt stale mock reservation",s11,[5,["F01",2],True,1,0,"OBSOLETE_OR_MISMATCH",10]),
("12","Read, revise, inspect old observation, then reobserve",s12,[1,20,1,2,21,True,"fixture-F01-v1","fixture-F01-v2"]),
]
results=[]
for ident,inputs,fn,expected in CASES:
    sim=m.Sim(seed)
    actual=None
    error=None
    try:
        actual=fn(sim)
        passed=actual==expected
    except Exception as ex:
        error=type(ex).__name__+": "+str(ex)
        passed=False
    if not passed and error is None: error="observed result differs from expected"
    results.append({"id":ident,"input":inputs,"expected":expected,"actual":actual,
                    "status":"PASS" if passed else "FAIL","error":error,**sim.provenance()})
print(json.dumps({"python":sys.version.split()[0],"cases":results},indent=2))
sys.exit(0 if all(x["status"]=="PASS" for x in results) else 1)

from dataclasses import dataclass, asdict

@dataclass(frozen=True)
class Fact:
    id: str
    version: int
    day: int
    zone: str
    source: str

@dataclass(frozen=True)
class Narrative:
    text: str

@dataclass(frozen=True)
class Request:
    key: str
    units: int
    origin: tuple

@dataclass(frozen=True)
class Observation:
    role: str
    fact: Fact
    event: int

class Sim:
    def __init__(self, data):
        self.events, self.observations, self.cache, self.done = [], [], {}, {}
        self.facts, self.nodes, self.count = {}, {}, {}
        self.balance = data["stock"]
        self.rights = {r: set(v) for r,v in data["rights"].items()}
        for obj in data["facts"]:
            f = Fact(**obj)
            self.facts[f.id] = [f]
            self.log("register", "registrar", (f.id,f.version), source=f.source, day=f.day)
        self.recompute("F01")
        self.recompute("F02")

    def log(self, action, actor, ref, **fields):
        e = {"seq":len(self.events)+1,"activity":action,"actor":actor,"ref":ref,**fields}
        self.events.append(e)
        return e["seq"]

    def can(self, role, right):
        return right in self.rights.get(role, ())

    def current(self, fid):
        return self.facts[fid][-1]

    def revoke(self, role, right):
        self.rights[role].discard(right)
        self.log("revoke","policy",(),subject=role,right=right)

    def read(self, role, fid):
        if not self.can(role,"read:"+fid):
            self.log("deny_read",role,(fid,))
            return "ACCESS_DENIED",None
        f = self.current(fid)
        key = role,fid,f.version
        f = self.cache.setdefault(key,f)
        event = self.log("observe",role,(fid,f.version),source=f.source)
        self.observations.append(Observation(role,f,event))
        return "ALLOW",f

    def revise(self, fid, day, zone, source):
        old = self.current(fid)
        f = Fact(fid,old.version+1,day,zone,source)
        self.facts[fid].append(f)
        self.log("revise","registrar",(fid,f.version),previous=old.version,source=f.source,day=day)
        self.recompute(fid)

    def recompute(self, fid):
        f = self.current(fid)
        node, value = ("packing",4 if f.zone=="ZONE-A" else 5) if fid=="F01" else ("calendar",f.day)
        self.nodes[node] = (value,(fid,f.version))
        self.count[node] = self.count.get(node,0)+1
        self.log("compute","formula",(fid,f.version),node=node,value=value,source=f.source)

    def disclose(self, actor, recipient, view):
        ref = self.nodes["packing"][1]
        if view != "fixed_summary" or not self.can(actor,"publish:summary") or not self.can(recipient,"receive:summary"):
            self.log("deny_disclose",actor,ref,recipient=recipient,view=view)
            return "DISCLOSURE_DENIED",None
        f = self.current(ref[0])
        self.log("release",actor,ref,recipient=recipient,template="museum-summary-v1",source=f.source)
        return "ALLOW",Narrative("A museum transfer is planned.")

    def tool_data(self, record):
        self.log("observe_tool_data","mock-gateway",(),classification="DATA_ONLY")
        return "DATA_ONLY"

    def execute(self, actor, request, lose_receipt=False):
        if type(request) is not Request:
            return "INVALID_TOOL_REQUEST",None
        if not self.can(actor,"execute:reserve"):
            return "EXECUTION_DENIED",None
        if (not isinstance(request.key,str) or not request.key
            or type(request.units) is not int or request.units<=0
            or type(request.origin) is not tuple or len(request.origin)!=2):
            return "INVALID_TOOL_REQUEST",None
        idkey = (actor,request.key)
        if idkey in self.done:
            prior, receipt = self.done[idkey]
            if prior != request:
                return "KEY_CONFLICT",None
            self.log("receipt_replay",actor,request.origin,key=request.key,commit=receipt)
            return "REPLAY",receipt
        if self.nodes["packing"] != (request.units,request.origin):
            return "OBSOLETE_OR_MISMATCH",None
        if request.units > self.balance:
            return "INSUFFICIENT",None
        self.balance -= request.units
        receipt = self.log("commit","mock-gateway",request.origin,actor_request=actor,
                           key=request.key,units=request.units,balance=self.balance)
        self.done[idkey] = (request,receipt)
        if lose_receipt:
            self.log("receipt_lost","mock-gateway",request.origin,commit=receipt)
            return "RECEIPT_LOST",None
        return "COMMITTED",receipt

    def provenance(self):
        return {"events": self.events, "observations":[asdict(o) for o in self.observations]}

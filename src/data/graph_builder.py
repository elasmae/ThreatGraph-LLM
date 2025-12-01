import networkx as nx
import torch
from torch_geometric.data import HeteroData
from .log_parser import heuristic_map_to_mitre

def build_threat_graph(mitre_list, log_events):
    G = nx.MultiDiGraph()
    # technique nodes
    for t in mitre_list:
        tid = t["id"]
        G.add_node(f"technique::{tid}", type="technique",
                   name=t.get("name",""), tactic=t.get("tactic",""))
        for r in t.get("related", []):
            G.add_node(f"technique::{r}", type="technique", name=r)
            G.add_edge(f"technique::{tid}", f"technique::{r}", type="related")
    # event nodes
    for i, ev in enumerate(log_events):
        eid = f"event::{i}"
        G.add_node(eid, type="event",
                   message=ev.get("message",""),
                   process=ev.get("process",""))
        mt = heuristic_map_to_mitre(ev)
        if mt != "UNKNOWN":
            tn = f"technique::{mt}"
            if tn in G:
                G.add_edge(eid, tn, type="mapped_to")
    data = HeteroData()
    idmap = {"technique":{}, "event":{}}
    # indexing
    for n, a in G.nodes(data=True):
        t = a.get("type")
        if t in idmap:
            idmap[t][n] = len(idmap[t])
    # features
    t_feats=[]
    for n, idx in idmap["technique"].items():
        a = G.nodes[n]
        t_feats.append(torch.tensor([len(a.get("name","")),
                                     len(a.get("tactic",""))], dtype=torch.float))
    data["technique"].x = torch.stack(t_feats) if t_feats else torch.zeros((0,2))
    e_feats=[]
    for n, idx in idmap["event"].items():
        a = G.nodes[n]
        e_feats.append(torch.tensor([len(a.get("process","")),
                                     len(a.get("message",""))], dtype=torch.float))
    data["event"].x = torch.stack(e_feats) if e_feats else torch.zeros((0,2))
    # edges
    se, te = [], []
    sr, tr = [], []
    for u, v, a in G.edges(data=True):
        et = a.get("type")
        if et == "mapped_to" and u in idmap["event"] and v in idmap["technique"]:
            se.append(idmap["event"][u]); te.append(idmap["technique"][v])
        if et == "related" and u in idmap["technique"] and v in idmap["technique"]:
            sr.append(idmap["technique"][u]); tr.append(idmap["technique"][v])
    if se:
        data["event","mapped_to","technique"].edge_index = torch.tensor([se,te])
    if sr:
        data["technique","related","technique"].edge_index = torch.tensor([sr,tr])
    return data, idmap

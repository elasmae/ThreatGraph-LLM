import torch
from torch import nn
from torch_geometric.nn import HeteroConv, GCNConv

class AttackGNN(nn.Module):
    def __init__(self, in_t, in_e, hidden=64):
        super().__init__()
        self.lin_t = nn.Linear(in_t, hidden)
        self.lin_e = nn.Linear(in_e, hidden)
        convs = {
            ("event","mapped_to","technique"): GCNConv(hidden, hidden),
            ("technique","related","technique"): GCNConv(hidden, hidden),
        }
        self.conv1 = HeteroConv(convs, aggr="sum")
        self.conv2 = HeteroConv(convs, aggr="sum")
        self.out = nn.Linear(hidden,1)

    def forward(self, data):
        x = {
            "technique": self.lin_t(data["technique"].x),
            "event": self.lin_e(data["event"].x),
        }
        x = self.conv1(x, data.edge_index_dict)
        x = {k: torch.relu(v) for k,v in x.items()}
        x = self.conv2(x, data.edge_index_dict)
        logits = self.out(x["technique"]).squeeze(-1)
        return logits

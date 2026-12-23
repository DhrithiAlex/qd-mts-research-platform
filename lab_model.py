import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/"src"))
import numpy as np
def number(label,default,lo,hi,step=None,integer=False):
    return dict(label=label,default=default,min=lo,max=hi,step=step,integer=integer)
def choice(label,default,choices):return dict(label=label,default=default,choices=choices)
def series(name,x,y):return dict(name=name,x=np.asarray(x,float).tolist(),y=np.asarray(y,float).tolist())
def result(metrics,xlabel,ylabel,curves,note):return dict(metrics=metrics,plot=dict(xlabel=xlabel,ylabel=ylabel,series=curves),note=note)

TITLE="Synthetic design-score laboratory"
DESCRIPTION="A transparent weighted-ranking demonstration using fictional design candidates; no materials or biological claims."
PARAMS={"stability":number("Simulated stability weight",3,0,10,1),"signal":number("Simulated signal weight",4,0,10,1),"fabrication":number("Simulated fabrication weight",2,0,10,1),"resource":number("Simulated resource efficiency weight",1,0,10,1)}
CANDIDATES=np.array([[8,6,9,5],[5,9,6,7],[7,7,5,9]],float)
def rank(weights):
    w=np.asarray(weights);return None if w.sum()==0 else 10*CANDIDATES@w/w.sum()
def run(stability,signal,fabrication,resource):
    s=rank([stability,signal,fabrication,resource])
    if s is None:
        return result({"Ranking":"Undefined: zero weights"},"Fictional candidate","Weighted score", [series("No ranking",[1,2,3],[0,0,0])],"No weights assigned; zero plotted only as placeholder. No candidate selected.")
    return result({"Candidate A":float(s[0]),"Candidate B":float(s[1]),"Candidate C":float(s[2]),"Highest illustrative score":", ".join("ABC"[i] for i in np.flatnonzero(np.isclose(s,s.max(),atol=1e-10,rtol=0)))},"Fictional candidate (1=A, 2=B, 3=C)","Weighted score (0–100)",[series("Synthetic score",[1,2,3],s)],"All four criteria values are invented numbers. This is weighted arithmetic, not a validated materials prediction, biomedical classifier or clinical recommendation.")
def verify():
    assert np.allclose(rank([1,0,0,0]),[80,50,70])
    assert rank([0,0,0,0]) is None
    assert np.allclose(rank([3,4,2,1]),rank([6,8,4,2]))

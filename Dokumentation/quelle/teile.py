import sys; sys.argv=[sys.argv[0]]
sys.path.insert(0,str(__import__("pathlib").Path(__file__).resolve().parents[2]/"CAD/Guition480_Gehaeuse/build123d"))
sys.dont_write_bytecode=True
import guition480 as g, bauteile as b
from build123d import *
F=dict(st="#f2b630",cv="#5b9bd5",tpu="#d8483f",grau="#5a5a5a",sup="#3fae6a")

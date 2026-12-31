import sys; sys.path.insert(0,'/home/claude/build')
from bd import *
import csv,io,datetime as D,statistics as S,collections
T='/tmp/claude-tool-results/d4af0133-3479-5050-b079-f96e06377e4b/'
def rows(f):
    st,b=body(T+f); return list(csv.DictReader(io.StringIO(b)))

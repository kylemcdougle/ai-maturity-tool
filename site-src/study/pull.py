# names every raw download so the study can be run again
import shutil,json
T='/tmp/claude-tool-results/d4af0133-3479-5050-b079-f96e06377e4b/'
M=json.load(open('manifest.json')) if __import__('os').path.exists('manifest.json') else {}
def add(d):
    for k,f in d.items(): shutil.copy(T+f,'raw/'+k+'.txt'); M[k]=f
    json.dump(M,open('manifest.json','w'),indent=1)

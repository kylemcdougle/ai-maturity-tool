import sys,re,json,glob,datetime as D
T='/tmp/claude-tool-results/d4af0133-3479-5050-b079-f96e06377e4b/'
def raw(p):
    f=glob.glob(T+p+'*')[0]; s=open(f).read(); d,_=json.JSONDecoder().raw_decode(s); return d['status'],d['body']
if __name__=='__main__':
    names=dict(a.split('=') for a in sys.argv[1:])
    for n,p in names.items():
        st,b=raw(p)
        try: d=json.loads(b)
        except Exception as e: print('##',n,st,'not json',b[:200]); continue
        print('##',n,st,d.get('name'),'| max',d.get('maxRecordCount'),'|',(d.get('description') or '')[:160].replace('\n',' '))
        if 'fields' in d and d['fields']: print('   ',', '.join(f"{x['name']}{'*' if 'Date' in x['type'] else ''}" for x in d['fields']))
        elif 'layers' in d: print('   layers',[(x['id'],x['name']) for x in d['layers']],'tables',[(x['id'],x['name']) for x in d.get('tables',[])])
        elif 'services' in d: print('   ',[x['name'] for x in d['services'] if re.search('ermit|bldg|build',x['name'],re.I)])
        elif 'error' in d: print('   ',d['error'])

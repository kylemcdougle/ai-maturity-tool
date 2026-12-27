import openpyxl,subprocess,shutil,sys,os,datetime as dt
S=sys.argv[1];os.makedirs('t',exist_ok=True)
def run(src,tab,edits,reads):
    p=f't/{src}';shutil.copy(f'x/{src}',p);wb=openpyxl.load_workbook(p);ws=wb[tab]
    for a,v in edits.items():
        (wb[a.split('!')[0]][a.split('!')[1]] if '!' in a else ws)[a] if 0 else None
        t=wb[a.split('!')[0]] if '!' in a else ws;t[a.split('!')[-1]].value=v
    wb.save(p);o=subprocess.run(['python3',S+'/recalc.py',p,'90'],capture_output=True,text=True).stdout
    assert '"total_errors": 0' in o,o
    w=openpyxl.load_workbook(p,data_only=True)[tab];return [w[a].value for a in reads]
print('--vendor');V='G3C-vendor-scorecard.xlsx'
w=openpyxl.load_workbook('x/'+V)['Score']
rows={w.cell(r,1).value:r for r in range(1,40)}
R=rows['Score out of 100'];print([w.cell(r,1).value for r in (13,22,R)])
print(run(V,'Score',{},['A2']+[c+str(R+k) for k in range(4) for c in 'DEFG']))
print(run(V,'Score',{'E13':1,'E14':1},['A2']))
# clear everything
bl={c+str(r):None for c in 'DEFGH' for r in list(range(6,11))+list(range(13,23))};print(run(V,'Score',{**bl,'D4':None,'E4':None,'F4':None},['A2']))
print(run(V,'Score',{'F7':'Yes','F13':5,'F14':5,'F15':5,'F16':5,'F17':5,'F18':5,'F19':5,'F20':5,'F21':5,'F22':5},['A2','F'+str(R)]))
print('--contract');C='G3C-contract-risk-check.xlsx'
w=openpyxl.load_workbook('x/'+C)['Check'];q=[r for r in range(13,60) if isinstance(w.cell(r,1).value,int)];print(len(q))
A=['A2','D4','D5','D6','E5','E6','E7','E8','E9']
print(run(C,'Check',{},A));print(run(C,'Check',{f'E{r}':'Yes' for r in q},A));print(run(C,'Check',{f'E{r}':None for r in q},A));print(run(C,'Check',{f'E{r}':'No' for r in q},A))
print('--cost');K='G3C-five-year-cost.xlsx';w=openpyxl.load_workbook('x/'+K)['Cost'];rr={w.cell(r,1).value:r for r in range(1,45)};T=rr['Five-year total'];o=rr['Total one-time cost']
print(run(K,'Cost',{},['A2']+[c+str(T) for c in 'BCD']+[c+str(o) for c in 'BCD']+[c+str(T+2) for c in 'BCD']))
# independent check
def tot(one,cu,yr,g):return sum(yr*(1+g)**k for k in range(5))+one*(1+cu)
print(tot(0,0,485000,.05),tot(885000,.15,370000,.04),tot(820000,.15,370000,.07))
print(run(K,'Cost',{'B'+str(rr['What if one-time costs run over by this much?']):2.43},['A2']));print(run(K,'Cost',{'B4':None,'C4':None},['A2']))
print('--fee');Fz='G3C-permit-fee-check.xlsx';print(run(Fz,'Fees',{},['A2','H12','I12','J12','K12','L12','M12','M19','B32','C32','H32','I32','K32','M32']))
print('check fence',(15*42+20*68+30*61)/60*1.35+9)
print(run(Fz,'Fees',{f'{c}{r}':None for c in 'ABCDEFG' for r in range(12,32)},['A2','M12']));print(run(Fz,'Fees',{'C12':500,'D13':None},['A2','M12','M13']))
print('--clock');Z='G3C-permit-clock.xlsx';d=dt.date

fix={'C7':d(2026,12,14),'C8':d(2026,11,2),'C9':d(2026,11,20),'F9':d(2026,12,10),'C10':d(2026,12,8),'D10':'Sample: second look','E10':6,'C11':d(2026,10,30),'F11':d(2026,12,9)}
c=[c+str(r) for r in range(7,12) for c in 'GHI']
print(run(Z,'Clock',{},['A2']+c));print(run(Z,'Clock',{**fix,'B4':d(2026,12,25)},['A2']+c));print(run(Z,'Clock',{**fix,'B4':d(2027,1,20)},['A2']+c))
print(run(Z,'Clock',{**{f'{c}{r}':None for c in 'ABCDEF' for r in range(7,12)},'B4':d(2027,1,4),'A7':'X','C7':d(2026,12,31),'D7':'Sample: second look'},['A2','G7','H7','I7']))

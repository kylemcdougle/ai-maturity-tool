from lib import *
from openpyxl.chart import BarChart,Reference
import datetime as dt
# ---------- 1. vendor scorecard ----------
wb=Workbook()
start(wb,'Vendor scorecard','Compare up to five permitting or licensing systems and see who leads, and who misses a must-have.',
["Type the vendor names across the top of the Score tab.","Answer Yes or No for each must-have. A single No takes a vendor out of the lead.","Set the weights before proposals arrive, and share them if your rules allow. Weights can add up to any total.","After each demo, give every item 0 to 5. Use the \"Ask them to show you\" column as your demo script.","Read the gold bar for the answer. Write down why you gave each score."],
["It does not replace your purchasing rules. Check them, and check with your purchasing office, before you score a live bid.","It does not compare price. Use the five-year cost workbook for that, next to this one.","A score is only as good as the notes behind it. The 18F guide prefers written pros and cons to scores alone, so keep notes."],
[DERISK,('The demo questions and the starting weights are G3C\'s own suggestions, not a published standard. Change them to fit your office.',None)],'Score')
ws=wb.create_sheet('Score');setup(ws)
widths(ws,{'A':46,'B':44,'C':10,'D':14,'E':14,'F':14,'G':14,'H':14,'I':40})
put(ws,'A1','Vendor scorecard',b=True,s=18);ws.row_dimensions[1].height=28
V='DEFGH'
head(ws,'A4','Vendor names','left');head(ws,'B4','');head(ws,'C4','')
for c,n in zip(V,['Vendor A','Vendor B','Vendor C',None,None]):inp(ws,f'{c}4',n).font=Font(name=F,bold=True,color='0000FF')
head(ws,'I4','Your notes','left')
band(ws,'A5:I5','Must-haves: pick Yes or No')
must=[("Our data can be exported in a usable format, any time and at the end","Ask to see an export file opened in Excel."),
("Three governments like ours are live and will take our call","Ask for names, dates and the original budget."),
("The price lists licenses and labor separately","Ask for the itemized sheet, not a total."),
("Normal upgrades still work after our changes","Ask what happened at the last upgrade."),
("It meets our security and accessibility rules in writing","Ask for the latest test reports.")]
ms=[['Yes','Yes','Yes'],['Yes','Yes','No'],['Yes','Yes','Yes'],['Yes','Yes','Yes'],['Yes','Yes','Yes']]
r=6;m0=r
for (q,d),s in zip(must,ms):
    put(ws,f'A{r}',q,bd=True);put(ws,f'B{r}',d,bd=True,c=GREY,s=10);put(ws,f'C{r}','Must',h='center',bd=True,s=10)
    for k,c in enumerate(V):inp(ws,f'{c}{r}',s[k] if k<3 else None)
    inp(ws,f'I{r}',h='left');ws.row_dimensions[r].height=32;r+=1
m1=r-1;dv(ws,f'D{m0}:H{m1}',['Yes','No'])
band(ws,f'A{r}:I{r}','Scores: 0 = could not show it, 3 = works with some effort, 5 = works today, no extra cost');r+=1
head(ws,f'A{r}','What we care about','left');head(ws,f'B{r}','Ask them to show you','left');head(ws,f'C{r}','Weight')
for c in V:head(ws,f'{c}{r}',f'=IF({c}$4="","",{c}$4)')
head(ws,f'I{r}','Your notes','left');r+=1
crit=[("A resident can apply, pay and check status on a phone","Hand them your phone. Ask them to file a fence permit.",12,[4,3,5]),
("It catches missing items before the form is sent","Leave out a drawing. See what happens.",10,[3,4,4]),
("Our own staff can change a form, fee or step","Ask them to add a question live, with no code.",12,[3,5,2]),
("Plan review and inspections fit how we work","Walk one real permit from start to finish.",12,[4,4,3]),
("The deadline clock starts, pauses and warns us","Ask for a paused permit and its new due date.",10,[2,4,3]),
("Fees and refunds calculate correctly","Give them your hardest fee to work out.",8,[4,4,4]),
("We can make the reports we need ourselves","Ask for late permits by type, built live.",8,[3,4,3]),
("It connects to our map, finance and records systems","Ask to see a working connection, not a slide.",10,[4,3,3]),
("The plan to move old data includes practice runs","Ask how many practice runs, and who checks them.",8,[3,4,2]),
("The people we met will do the work","Ask each person what they did on their last project.",10,[4,4,3])]
c0=r
for q,d,w,s in crit:
    put(ws,f'A{r}',q,bd=True);put(ws,f'B{r}',d,bd=True,c=GREY,s=10);inp(ws,f'C{r}',w)
    for k,c in enumerate(V):inp(ws,f'{c}{r}',s[k] if k<3 else None)
    inp(ws,f'I{r}',h='left');ws.row_dimensions[r].height=32;r+=1
c1=r-1;num(ws,f'D{c0}:H{c1}',0,5,'Use a number from 0 to 5.');num(ws,f'C{c0}:C{c1}',0,100,'Use a weight from 0 to 100.')
band(ws,f'A{r}:I{r}','Results');r+=1;R=r
rows=['Score out of 100','Must-haves','Items left to fill in','Score used for the lead']
for k,t in enumerate(rows):put(ws,f'A{R+k}',t,b=k==0,bd=True);put(ws,f'B{R+k}',["Weighted average of the scores above","A single No means it cannot lead","Blank must-haves and scores","Counts only finished vendors with every must-have"][k],c=GREY,s=10,bd=True);put(ws,f'C{R+k}',None,bd=True)
for c in V:
    out(ws,f'{c}{R}',f'=IF(OR({c}$4="",COUNT({c}{c0}:{c}{c1})=0,SUM($C{c0}:$C{c1})=0),"",SUMPRODUCT($C{c0}:$C{c1},{c}{c0}:{c}{c1})/SUM($C{c0}:$C{c1})*20)','0',b=True)
    out(ws,f'{c}{R+1}',f'=IF({c}$4="","",IF(COUNTIF({c}{m0}:{c}{m1},"No")>0,"Misses "&COUNTIF({c}{m0}:{c}{m1},"No"),IF(COUNTIF({c}{m0}:{c}{m1},"Yes")=ROWS({c}{m0}:{c}{m1}),"All met","Not done")))')
    out(ws,f'{c}{R+2}',f'=IF({c}$4="","",COUNTBLANK({c}{m0}:{c}{m1})+ROWS({c}{c0}:{c}{c1})-COUNT({c}{c0}:{c}{c1}))','0')
    out(ws,f'{c}{R+3}',f'=IF({c}$4="","",IF(AND({c}{R+1}="All met",{c}{R+2}=0),{c}{R},""))','0')
rg=f'$D${R+3}:$H${R+3}'
answer(ws,'A2:I2',f'=IF(COUNT({rg})=0,"No clear leader yet. Finish the yellow cells for at least one vendor that meets every must-have.",IF(COUNT({rg})=1,INDEX($D$4:$H$4,MATCH(MAX({rg}),{rg},0))&" is the only finished vendor that meets every must-have, with "&TEXT(MAX({rg}),"0")&" out of 100.",IF(MAX({rg})-LARGE({rg},2)<5,"Too close to call: the top two are "&TEXT(MAX({rg})-LARGE({rg},2),"0.0")&" points apart. Call their customers before you choose.",INDEX($D$4:$H$4,MATCH(MAX({rg}),{rg},0))&" leads with "&TEXT(MAX({rg}),"0")&" out of 100, "&TEXT(MAX({rg})-LARGE({rg},2),"0")&" points ahead of the next vendor.")))')
ws.row_dimensions[2].height=44;ws.row_dimensions[3].height=8;ws.freeze_panes='D5'
ws.conditional_formatting.add(f'D{m0}:H{m1}',CellIsRule(operator='equal',formula=['"No"'],fill=fill(PINK)))
ws.conditional_formatting.add(f'D{R+1}:H{R+1}',FormulaRule(formula=[f'LEFT(D{R+1},6)="Misses"'],fill=fill(PINK)))
ws.conditional_formatting.add(f'D{R+1}:H{R+1}',CellIsRule(operator='equal',formula=['"All met"'],fill=fill(MINT)))
wb.active=1;wb.save('x/G3C-vendor-scorecard.xlsx')
# ---------- 2. contract risk check ----------
wb=Workbook()
start(wb,'Contract risk check','Answer 26 plain questions before you sign a software contract. See what to fix first.',
["Open the contract and the Check tab side by side.","Pick Yes, Partly, No or Not sure for each question. Not sure counts as a gap, because you need to find out.","Read the gold bar, then the \"Fix these first\" list.","Take that list to your lawyer and your purchasing office before you sign."],
["It is not legal advice, and it does not read the contract for you.","It does not know your state or local purchasing law.","A high score does not make a contract safe. It means you asked good questions."],
[DERISK,BREEZE,('The questions and weights are G3C\'s own, informed by the two reports above and common contract practice.',None)],'Check')
ws=wb.create_sheet('Check');setup(ws)
widths(ws,{'A':5,'B':58,'C':56,'D':12,'E':13,'F':10,'G':34})
put(ws,'A1','Contract risk check',b=True,s=18,w=False);ws.row_dimensions[1].height=28
Q=[('Money',[("The total price has a ceiling the vendor cannot pass","Without one, a late project can keep billing you.",3,None),
("The price is broken out: licenses, labor, hosting and support","You cannot question a cost you cannot see.",3,None),
("Yearly price increases have a cap","A low first year can hide a high fifth year.",3,None),
("Changes need our written OK and a price first","Small changes add up quickly.",2,None)]),
('Getting paid and being done',[("We pay for working pieces we have accepted, not calendar dates","Paying by date removes your best leverage.",3,None),
("Some payment is held back until final acceptance","It keeps attention on the last hard 10 percent.",2,None),
("The contract says how we test and who signs off","\"Done\" should not be a matter of opinion.",3,None)]),
('Quality',[("It lists quality checks we can measure","For example tests, security, accessibility and documentation.",3,None),
("We see working software every few weeks","Slides are not software.",2,None),
("Serious defects must be fixed before go-live","California's auditor found nearly 1,700 open defects when testing of one licensing system began.",3,None),
("Missed uptime or slow support earns us a credit","A promise with no cost is a hope.",2,None)]),
('Your data and your work',[("It says we own our data","It sounds obvious. Check that it is written down.",3,None),
("We can export all of it, in a common format, at a set price","You will need this the day you leave.",3,None),
("It says who owns custom code and settings","You may want to reuse or repair them.",2,None),
("The vendor must help us move out, at a set price","Leaving costs more when the price is not agreed.",3,None)]),
('People',[("Key people are named and cannot be swapped without our OK","The team you met should be the team you get.",2,None),
("We have one full-time person with power to decide","18F lists a dedicated product owner as a key principle.",3,None),
("An outside reviewer reports to our leaders, not to the vendor","Warnings only help if someone in charge hears them.",2,None)]),
('Stopping and surprises',[("We can end it early and keep what we paid for","California's auditor found that accepted contract changes weakened this right on one licensing system.",3,None),
("The work is split into short stages we can stop","A small stop is cheaper than a big one.",3,None),
("Every change to our standard terms was reviewed, with the reason written down","The same audit asked for this record.",3,None),
("It says who tells whom, and who pays, after a data breach","Decide this on a calm day.",3,None),
("We can leave if the money is not budgeted next year","Councils budget one year at a time.",3,None),
("It says what happens with public records requests and record keeping","Your records laws still apply when a company holds the records.",2,None),
("Our lawyer has reviewed the insurance and liability limits","A low limit moves the risk to you.",2,None),
("Our price and data rights continue if the vendor is sold or ends the product","Products and owners change.",2,None)])]
r=12;head(ws,f'A{r}','#');head(ws,f'B{r}','Does the contract do this?','left');head(ws,f'C{r}','Why it matters','left');head(ws,f'D{r}','Matters how much? (1-3)');head(ws,f'E{r}','Your answer');head(ws,f'F{r}','Gap points');head(ws,f'G{r}','Section number or note','left');ws.row_dimensions[r].height=30
r+=1;q0=r;n=0
for g,items in Q:
    band(ws,f'A{r}:G{r}',g);r+=1
    for q,y,w,a in items:
        n+=1;put(ws,f'A{r}',n,h='center',bd=True);put(ws,f'B{r}',q,bd=True);put(ws,f'C{r}',y,bd=True,c=GREY,s=10);inp(ws,f'D{r}',w);inp(ws,f'E{r}',a)
        out(ws,f'F{r}',f'=IF(E{r}="","",D{r}*IF(E{r}="Yes",0,IF(E{r}="Partly",0.5,1)))','0.0;-0.0;-');inp(ws,f'G{r}',h='left')
        put(ws,f'I{r}',f'=IF(F{r}="",0,IF(F{r}=0,0,F{r}+(1000-A{r})/1000000))',c='FFFFFF',s=8)
        ws.row_dimensions[r].height=32;r+=1
q1=r-1;dv(ws,f'E{q0}:E{q1}',['Yes','Partly','No','Not sure']);num(ws,f'D{q0}:D{q1}',1,3,'Use 1, 2 or 3.')
put(ws,f'I{q0-1}','Sorting helper',c='FFFFFF',s=8);ws.column_dimensions['I'].hidden=True
E=f'$E${q0}:$E${q1}';D=f'$D${q0}:$D${q1}';G=f'$F${q0}:$F${q1}';H=f'$I${q0}:$I${q1}'
put(ws,'A4','Protected',b=True,w=False);out(ws,'D4',f'=IF(COUNTIF({E},"?*")=0,"",1-SUM({G})/SUMIF({E},"?*",{D}))','0%',b=True)
put(ws,'C4','Share of the weighted protections you have so far',c=GREY,s=10)
put(ws,'A5','High-risk gaps',b=True,w=False);out(ws,'D5',f'=COUNTIFS({D},3,{E},"No")+COUNTIFS({D},3,{E},"Not sure")','0',b=True)
put(ws,'C5','Items marked 3 that you answered No or Not sure',c=GREY,s=10)
put(ws,'A6','Left to answer',b=True,w=False);out(ws,'D6',f'={n}-COUNTIF({E},"?*")','0',b=True)
put(ws,'C6','Blank answers',c=GREY,s=10)
answer(ws,'A2:G2',f'=IF(D6={n},"Start with question 1.",IF(D5>0,IF(D5=1,"Pause before you sign: 1 high-risk gap to close.","Pause before you sign: "&D5&" high-risk gaps to close."),IF(D6>0,"No high-risk gaps so far. "&D6&" questions left.",IF(D4=1,"No gaps found. Still have your lawyer read it before you sign.","No high-risk gaps. Work through the list below, then ask your lawyer to read it."))))')
ws.row_dimensions[2].height=40
put(ws,'E4','Fix these first',b=True,w=False)
for k in range(1,6):
    a=f'E{4+k}';ws.merge_cells(f'E{4+k}:G{4+k}');put(ws,a,f'=IF(LARGE({H},{k})=0,"-","{k}. "&INDEX($B${q0}:$B${q1},MATCH(LARGE({H},{k}),{H},0)))',s=10);ws.row_dimensions[4+k].height=30
ws.freeze_panes=f'A{q0}'
for v,c in(('No',PINK),('Not sure',PINK),('Yes',MINT)):ws.conditional_formatting.add(f'E{q0}:E{q1}',CellIsRule(operator='equal',formula=[f'"{v}"'],fill=fill(c)))
wb.active=1;
for row in wb.worksheets[0].iter_rows():
    for c in row:
        if isinstance(c.value,str) and 'made-up samples' in c.value:c.value='Every answer starts blank. Nothing is filled in for you.'
        if isinstance(c.value,str) and c.value.startswith('Version 1'):c.value=c.value.replace('Version 1, December 2026','Version 2, December 2026')
wb.save('x/G3C-contract-check.xlsx')
# ---------- 3. five-year cost ----------
wb=Workbook()
start(wb,'Five-year cost comparison','See what each option really costs over five years, not just the price in the proposal.',
["Name up to three options. Make one of them \"Keep what we have\" so doing nothing has a price too.","Fill in the one-time costs. Include your own staff time, which proposals often leave out.","Fill in the first-year running costs and how much they rise each year.","Change the overrun number to see if your cheapest option still wins when things go badly."],
["It does not adjust for inflation or interest beyond the yearly increase you type in. Ask your finance office if they need that.","It does not measure benefits such as faster permits. The cheapest option is not always the best one.","The sample dollar amounts are invented. They are not market prices."],
[DERISK,BREEZE],'Cost')
ws=wb.create_sheet('Cost');setup(ws);widths(ws,{'A':46,'B':18,'C':18,'D':18,'E':48})
put(ws,'A1','Five-year cost comparison',b=True,s=18);ws.row_dimensions[1].height=28
O='BCD'
head(ws,'A4','Option names','left')
for c,n in zip(O,['Keep what we have','Option A','Option B']):inp(ws,f'{c}4',n).font=Font(name=F,bold=True,color='0000FF')
head(ws,'E4','What to include','left')
band(ws,'A5:E5','One-time costs ($)')
one=[("Setup and configuration",[0,420000,300000],"Vendor labor to set up forms, fees and steps"),("Moving old data",[0,90000,70000],"Cleaning, moving and checking, including practice runs"),("Connections to other systems",[0,80000,120000],"Map, finance, records and payments"),("Training and change support",[0,40000,35000],"Include time to update guides and web pages"),("Our staff time on the project",[0,180000,220000],"Hours times pay and benefits, even if nobody is hired"),("Outside review or project help",[0,75000,75000],"Independent checks, testing or legal help")]
r=6;a0=r
for t,v,w in one:
    put(ws,f'A{r}',t,bd=True);[inp(ws,f'{c}{r}',x,'$#,##0;($#,##0);-') for c,x in zip(O,v)];put(ws,f'E{r}',w,c=GREY,s=10,bd=True);r+=1
a1=r-1
put(ws,f'A{r}','Safety cushion on one-time costs',bd=True);[inp(ws,f'{c}{r}',x,'0%') for c,x in zip(O,[0,.15,.15])];put(ws,f'E{r}','Extra percent you plan for from the start',c=GREY,s=10,bd=True);cu=r;r+=1
put(ws,f'A{r}','Total one-time cost',b=True,bd=True);[out(ws,f'{c}{r}',f'=SUM({c}{a0}:{c}{a1})*(1+{c}{cu})','$#,##0;($#,##0);-',b=True) for c in O];put(ws,f'E{r}',None,bd=True);ot=r;r+=1
band(ws,f'A{r}:E{r}','Running costs in year one ($)');r+=1;b0=r
run=[("Licenses or subscription",[140000,210000,160000],"Every user, every module"),("Hosting and security",[60000,0,25000],"Enter 0 if it is in the subscription"),("Support and fixes",[130000,30000,40000],"Vendor support and paid changes"),("Our staff time to run it",[230000,120000,135000],"Help desk, reports and workarounds"),("Anything else each year",[10000,10000,10000],"Payment fees, training for new staff")]
for t,v,w in run:
    put(ws,f'A{r}',t,bd=True);[inp(ws,f'{c}{r}',x,'$#,##0;($#,##0);-') for c,x in zip(O,v)];put(ws,f'E{r}',w,c=GREY,s=10,bd=True);r+=1
b1=r-1
put(ws,f'A{r}','Yearly increase',bd=True);[inp(ws,f'{c}{r}',x,'0.0%') for c,x in zip(O,[.05,.04,.07])];put(ws,f'E{r}','Use the cap in the contract. No cap? Try a high number.',c=GREY,s=10,bd=True);gi=r;r+=1
put(ws,f'A{r}','Total for year one',b=True,bd=True);[out(ws,f'{c}{r}',f'=SUM({c}{b0}:{c}{b1})','$#,##0;($#,##0);-',b=True) for c in O];put(ws,f'E{r}',None,bd=True);y1=r;r+=1
band(ws,f'A{r}:E{r}','Results');r+=1
Y=r
for k in range(5):
    put(ws,f'A{r}',f'Year {k+1}',bd=True)
    for c in O:out(ws,f'{c}{r}',f'={c}{y1}+{c}{ot}' if k==0 else f'={c}{y1}*(1+{c}{gi})^{k}','$#,##0;($#,##0);-')
    put(ws,f'E{r}','Includes all one-time costs' if k==0 else None,c=GREY,s=10,bd=True);r+=1
T=r;put(ws,f'A{r}','Five-year total',b=True,bd=True);[out(ws,f'{c}{r}',f'=SUM({c}{Y}:{c}{r-1})','$#,##0;($#,##0);-',b=True,bg=PAPER) for c in O];put(ws,f'E{r}',None,bd=True);r+=1
put(ws,f'A{r}','Permits and licenses handled each year',bd=True);inp(ws,f'B{r}',12000,'#,##0');put(ws,f'C{r}',None,bd=True);put(ws,f'D{r}',None,bd=True);put(ws,f'E{r}','One number for all options',c=GREY,s=10,bd=True);pv=r;r+=1
put(ws,f'A{r}','System cost for each permit or license',bd=True);[out(ws,f'{c}{r}',f'=IF(OR($B${pv}=0,{c}$4=""),"",{c}{T}/5/$B${pv})','$#,##0.00') for c in O];put(ws,f'E{r}',None,bd=True);r+=1
band(ws,f'A{r}:E{r}','Bad-day test');r+=1
put(ws,f'A{r}','What if one-time costs run over by this much?',bd=True);inp(ws,f'B{r}',.5,'0%');put(ws,f'C{r}',None,bd=True);put(ws,f'D{r}',None,bd=True);put(ws,f'E{r}',"California's BreEZe licensing system went from a $28 million estimate in 2009 to $96 million in 2015, for about half the planned offices. That is a rise of about 243%.",c=GREY,s=10,bd=True);ws.row_dimensions[r].height=56;ov=r;r+=1
put(ws,f'A{r}','Five-year total after the overrun',b=True,bd=True);[out(ws,f'{c}{r}',f'={c}{T}+{c}{ot}*$B${ov}','$#,##0;($#,##0);-',b=True,bg=PAPER) for c in O];put(ws,f'E{r}',None,bd=True);TO=r;r+=1
# helper rows: ignore unnamed options and options with no numbers
for k,(t,src) in enumerate((('Used to find the lowest total',T),('Used after the overrun',TO))):
    put(ws,f'A{r}',t,s=9,c=GREY,bd=True)
    for c in O:out(ws,f'{c}{r}',f'=IF(OR({c}$4="",{c}{T}=0),"",{c}{src})','$#,##0;($#,##0);-').font=Font(name=F,size=9,color=GREY)
    put(ws,f'E{r}',None,bd=True)
    if k==0:h1=r
    else:h2=r
    r+=1
h=lambda x:f'$B${x}:$D${x}'
nm=lambda x:f'INDEX($B$4:$D$4,MATCH(MIN({h(x)}),{h(x)},0))'
answer(ws,'A2:E2',f'=IF(COUNT({h(h1)})<2,"Fill in at least two options to compare them.",{nm(h1)}&" costs the least over five years: "&TEXT(MIN({h(h1)}),"$#,##0")&", which is "&TEXT(SMALL({h(h1)},2)-MIN({h(h1)}),"$#,##0")&" less than the next option. "&IF({nm(h1)}={nm(h2)},"It still costs the least if one-time costs run over by "&TEXT($B${ov},"0%")&".","But if one-time costs run over by "&TEXT($B${ov},"0%")&", "&{nm(h2)}&" costs the least."))')
ws.row_dimensions[2].height=62;ws.row_dimensions[3].height=8;ws.freeze_panes='B5'
num(ws,f'B{a0}:D{a1}',0,1e12,'Use a dollar amount of 0 or more.');num(ws,f'B{b0}:D{b1}',0,1e12,'Use a dollar amount of 0 or more.')
ch=BarChart();ch.type='bar';ch.style=10;ch.title='Five-year total';ch.legend=None
ch.add_data(Reference(ws,min_col=2,max_col=4,min_row=T,max_row=T),from_rows=True,titles_from_data=False);ch.set_categories(Reference(ws,min_col=2,max_col=4,min_row=4,max_row=4))
ch.series[0].graphicalProperties.solidFill=TEAL;ch.height=6.5;ch.width=24;ch.roundedCorners=False;ch.title.overlay=False;ch.x_axis.delete=False;ch.y_axis.delete=False;ch.y_axis.scaling.min=0;ch.y_axis.numFmt='$#,##0';ch.gapWidth=60;ch.y_axis.majorGridlines=None;ch.x_axis.scaling.orientation='maxMin'
ws.add_chart(ch,f'A{r+1}')
wb.active=1;wb.save('x/G3C-five-year-cost.xlsx')
# ---------- 4. permit fee check ----------
wb=Workbook()
start(wb,'Permit fee check','Find out what each permit costs you, how much your fees cover, and where the gap is.',
["Type the hourly cost of each kind of staff: pay plus benefits.","Add your overhead percent. That covers things like rent, managers and shared services. Your finance office may already have one.","List your permits. Use the average minutes staff spend on one permit. Ask the people who do the work.","Pick how much of the cost each fee should cover. That is a policy choice, so write down who made it."],
["It does not tell you what to charge. Leaders may choose to charge less than the full cost for good reasons.","It does not know your fee law. Many places limit fees to the cost of the service, so ask your lawyer before you change one.","It is an estimate based on averages. It is not a formal fee study."],
[GFOA,('GFOA, Measuring the Full Cost of Government Service','https://gfoa.org/materials/full-cost-accounting-for-government-services')],'Fees')
ws=wb.create_sheet('Fees');setup(ws)
widths(ws,{'A':32,'B':12,'C':12,'D':11,'E':11,'F':11,'G':11,'H':13,'I':12,'J':13,'K':14,'L':14,'M':15})
put(ws,'A1','Permit fee check',b=True,s=18,w=False);ws.row_dimensions[1].height=28
band(ws,'A4:M4','Step 1: What an hour of work costs')
for a,t,v,nf in(('A5','Front counter, per hour',42,'$#,##0.00'),('A6','Plan review, per hour',68,'$#,##0.00'),('A7','Inspection, per hour',61,'$#,##0.00'),('A8','Overhead added on top',.35,'0%'),('A9','Software cost for each permit',9,'$#,##0.00')):
    put(ws,a,t,bd=True);inp(ws,'B'+a[1:],v,nf)
ws.merge_cells('D5:M9');put(ws,'D5','Pay plus benefits for one hour of that work. For software, divide your yearly permit system cost by the number of permits. The five-year cost workbook gives you that number.',c=GREY,s=10,v_='top')
band(ws,'A10:M10','Step 2: Your permits')
for c,t in zip('ABCDEFGHIJKLM',['Permit type','Permits a year','Average fee today','Counter minutes','Review minutes','Inspect minutes','Goal: share of cost to cover','Real cost of one','Share covered today','Gap on each permit','Gap in a year','Fee that meets the goal','Result']):head(ws,f'{c}11',t)
ws.row_dimensions[11].height=46
sm=[('Fence',420,45,15,20,30,1),('Water heater',610,60,10,5,30,1),('Reroof',380,120,12,15,45,1),('Home remodel',290,310,30,150,180,1),('New house',85,1650,60,600,540,1),('Shop or office remodel',140,540,45,300,240,1),('Sign',160,75,15,40,30,1),('Food truck',55,50,30,45,60,.5)]
p0=12;N=20
for k in range(N):
    r=p0+k;v=sm[k] if k<len(sm) else (None,)*7
    for c,x,nf in zip('ABCDEFG',v,[None,'#,##0','$#,##0.00','0','0','0','0%']):inp(ws,f'{c}{r}',x,nf,h='left' if c=='A' else 'center')
    z=f'OR($A{r}="",COUNT($B{r}:$F{r})<5)'
    out(ws,f'H{r}',f'=IF({z},"",(D{r}*$B$5+E{r}*$B$6+F{r}*$B$7)/60*(1+$B$8)+$B$9)','$#,##0.00')
    out(ws,f'I{r}',f'=IF(OR({z},N(H{r})=0),"",C{r}/H{r})','0%')
    out(ws,f'J{r}',f'=IF({z},"",MAX(0,H{r}-C{r}))','$#,##0.00;($#,##0.00);-')
    out(ws,f'K{r}',f'=IF({z},"",J{r}*B{r})','$#,##0;($#,##0);-')
    out(ws,f'L{r}',f'=IF({z},"",H{r}*IF(G{r}="",1,G{r}))','$#,##0.00')
    out(ws,f'M{r}',f'=IF({z},IF(COUNTA(A{r}:F{r})=0,"","Finish this row"),IF(C{r}>H{r}*1.02,"Above cost: check",IF(C{r}>=L{r}*0.98,"Meets goal","Below goal")))')
p1=p0+N-1;t=p1+1
put(ws,f'A{t}','All permits',b=True,bd=True,bg=PAPER)
ok=f'$H${p0}:$H${p1}'
out(ws,f'B{t}',f'=SUMIF({ok},">0",B{p0}:B{p1})','#,##0',b=True,bg=PAPER)
for c in 'CDEFGJL':out(ws,f'{c}{t}',None,bg=PAPER)
# money totals use SUMPRODUCT over finished rows only
fin=f'ISNUMBER({ok})*1'
out(ws,f'C{t}',f'=SUMPRODUCT({fin},B{p0}:B{p1},C{p0}:C{p1})','$#,##0',b=True,bg=PAPER)
out(ws,f'H{t}',f'=SUMPRODUCT({fin},B{p0}:B{p1},H{p0}:H{p1})','$#,##0',b=True,bg=PAPER)
out(ws,f'I{t}',f'=IF(H{t}=0,"",C{t}/H{t})','0%',b=True,bg=PAPER)
out(ws,f'K{t}',f'=SUM(K{p0}:K{p1})','$#,##0;($#,##0);-',b=True,bg=PAPER)
out(ws,f'M{t}',f'=COUNTIF(M{p0}:M{p1},"Below goal")&" below goal"',b=True,bg=PAPER)
put(ws,f'A{t+1}','In the last row, the fee and real cost columns show yearly totals.',s=9,c=GREY,w=False)
K=f'$K${p0}:$K${p1}'
answer(ws,'A2:M2',f'=IF(COUNT({ok})=0,"Fill in one permit row to begin.","Your fees cover "&TEXT(I{t},"0%")&" of what these permits cost you."&IF(MAX({K})>0," The biggest yearly gap is "&INDEX($A${p0}:$A${p1},MATCH(MAX({K}),{K},0))&", at "&TEXT(MAX({K}),"$#,##0")&" a year."," No permit costs more than its fee."))')
ws.row_dimensions[2].height=44;ws.row_dimensions[3].height=8;ws.freeze_panes='B12'
num(ws,f'B{p0}:F{p1}',0,1e9,'Use a number of 0 or more.');num(ws,f'G{p0}:G{p1}',0,1,'Use a percent from 0% to 100%.')
for v,c in(('Below goal',PINK),('Above cost: check',GOLD),('Meets goal',MINT),('Finish this row',INP)):ws.conditional_formatting.add(f'M{p0}:M{p1}',CellIsRule(operator='equal',formula=[f'"{v}"'],fill=fill(c)))
wb.active=1;wb.save('x/G3C-permit-fee-check.xlsx')
# ---------- 5. permit clock ----------
wb=Workbook()
GA=('Georgia Senate Bill 447 as signed, 2026 (land-disturbance permits)','https://gov.georgia.gov/document/2026-signed-legislation/sb-447/download')
WY=('Wyoming House Bill 2, Enrolled Act 16, 2026 (building permits for one- and two-unit homes)','https://wyoleg.gov/2026/Enroll/HB0002.pdf')
TN=('University of Tennessee MTAS, Public Chapter 1044 FAQ, 2026 (development applications)','https://www.mtas.tennessee.edu/system/files/mrln/books/main/PC_1044_FAQ.pdf')
FL=('Florida Statutes 553.792, 2026 (building permits)','https://m.flsenate.gov/Statutes/553.792')
WA=('Washington RCW 36.70B.080 (project permits)','https://app.leg.wa.gov/RCW/default.aspx?cite=36.70B.080')
start(wb,'Permit clock','Track due dates, paused days and late permits. See what needs a decision this week.',
["On the Rules tab, type your own deadlines and pick business or calendar days. Add the holidays your office takes.","On the Clock tab, add one row for each open permit. Start the clock on the date your rule says to use.","Type the days the clock was paused, for example while you waited for the applicant.","When you decide, type the date. The row turns green or red for you."],
["It does not know your law. Laws differ on when the clock starts, what pauses it and what happens if you miss it. Ask your lawyer to check the Rules tab.","It counts the day after the start date as day 1. If your law counts another way, change the start date.","It is a simple tracker for up to 60 permits, not a replacement for your permit system."],
[GA,WY,TN,FL,WA],'Clock')
rs=wb.create_sheet('Rules');setup(rs);widths(rs,{'A':34,'B':10,'C':14,'D':12,'E':4,'F':28,'G':16})
put(rs,'A1','Your rules and holidays',b=True,s=18,w=False);rs.row_dimensions[1].height=28
for a,t in zip('ABCD',['Rule name','Days','Kind of days','Warn me this many days before']):head(rs,f'{a}3',t)
rs.row_dimensions[3].height=44
for k,v in enumerate([('Sample: simple home permit',30,'Calendar',5),('Sample: plan review',30,'Business',5),('Sample: second look',10,'Business',3)]+[(None,)*4]*7):
    for c,x in zip('ABCD',v):inp(rs,f'{c}{4+k}',x,h='left' if c=='A' else 'center')
dv(rs,'C4:C13',['Business','Calendar'])
head(rs,'F3','Holiday','left');head(rs,'G3','Date')
hol=[("Veterans Day",dt.date(2026,11,11)),("Thanksgiving Day",dt.date(2026,11,26)),("Christmas Day",dt.date(2026,12,25)),("New Year's Day",dt.date(2027,1,1)),('Martin Luther King Jr. Day',dt.date(2027,1,18)),("Washington's Birthday",dt.date(2027,2,15)),('Memorial Day',dt.date(2027,5,31)),('Juneteenth (observed)',dt.date(2027,6,18)),('Independence Day (observed)',dt.date(2027,7,5)),('Labor Day',dt.date(2027,9,6)),('Columbus Day',dt.date(2027,10,11)),('Veterans Day',dt.date(2027,11,11)),('Thanksgiving Day',dt.date(2027,11,25)),('Christmas Day (observed)',dt.date(2027,12,24)),("New Year's Day 2028 (observed)",dt.date(2027,12,31))]
for k in range(20):
    v=hol[k] if k<len(hol) else (None,None)
    inp(rs,f'F{4+k}',v[0],h='left');inp(rs,f'G{4+k}',v[1],'mmm d, yyyy')
rs.merge_cells('F24:G24');put(rs,'F24','Federal holidays from November 2026 through 2027, to start you off. Change them to match your office.',s=9,c=GREY);rs.row_dimensions[24].height=28
band(rs,'A26:G26','How five states do it (checked December 25, 2026)')
for c,t in zip(['A','B','F'],['State and what it covers','Deadline','If you miss it']):head(rs,f'{c}27',t,'left')
rs.merge_cells('B27:E27');rs.merge_cells('F27:G27')
ex=[('Georgia: land-disturbance permits','5 days to check that it is complete. 45 days to decide, then 20 and 14 days for resubmitted plans.','Refund all fees. The applicant can go to court. Not automatic approval.'),
('Wyoming: one- and two-unit homes','10 business days to check that it is complete. 30 calendar days to decide.','Approved as submitted. Safety inspections still apply.'),
('Tennessee: development plans, from January 1, 2027','30 business days for written comments. 60 business days to approve or put on an agenda.','Approved as submitted. Building permits are not covered.'),
('Florida: many building permits','5, 30 or 60 business days, based on size and type.','The fee drops 10% for each business day missed, with exceptions.'),
('Washington: local project permits','65, 100 or 170 calendar days, based on public notice and hearing.','A 10% or 20% refund, unless the local government has taken certain steps.')]
for k,(a,b,c) in enumerate(ex):
    r=28+k;put(rs,f'A{r}',a,bd=True,s=10,b=True);rs.merge_cells(f'B{r}:E{r}');put(rs,f'B{r}',b,bd=True,s=10);rs.merge_cells(f'F{r}:G{r}');put(rs,f'F{r}',c,bd=True,s=10);rs.row_dimensions[r].height=48
rs.merge_cells('A33:G33');put(rs,'A33','A short summary, not legal advice. Each law has exceptions and pauses. Links to the full text are on the Start here tab.',s=9,c=GREY);rs.row_dimensions[33].height=28
ws=wb.create_sheet('Clock',1);setup(ws)
widths(ws,{'A':20,'B':30,'C':16,'D':28,'E':10,'F':16,'G':16,'H':12,'I':20,'J':32})
put(ws,'A1','Permit clock',b=True,s=18,w=False);ws.row_dimensions[1].height=28
put(ws,'A4','Today is',b=True);inp(ws,'B4','=TODAY()','mmm d, yyyy').font=Font(name=F,size=11,color=INK)
ws.merge_cells('C4:J4');put(ws,'C4','Leave this alone to use the real date, or type a date to test one.',s=10,c=GREY)
for c,t in zip('ABCDEFGHIJ',['Permit number','Address or name','Clock started','Rule','Days paused','Decision date','Due date','Days left','Status','Notes']):head(ws,f'{c}6',t)
ws.row_dimensions[6].height=30
D=dt.date
sm=[('SAMPLE-001','12 Maple Street, fence','=TODAY()-11','Sample: simple home permit',0,None),('SAMPLE-002','400 Main Street, office','=TODAY()-66','Sample: plan review',5,None),('SAMPLE-003','9 Oak Lane, garage','=TODAY()-40','Sample: simple home permit',0,'=TODAY()-20'),('SAMPLE-004','77 River Road, shop','=TODAY()-26','Sample: simple home permit',0,None),('SAMPLE-005','31 Hill Street, deck','=TODAY()-60','Sample: simple home permit',4,'=TODAY()-20')]
r0=7;M=60;r1=r0+M-1
for k in range(M):
    r=r0+k;v=sm[k] if k<len(sm) else (None,)*6
    for c,x,nf in zip('ABCDEF',v,[None,None,'mmm d, yyyy',None,'0','mmm d, yyyy']):inp(ws,f'{c}{r}',x,nf,h='left' if c in 'ABD' else 'center')
    inp(ws,f'J{r}',h='left')
    ix=lambda col:f'INDEX(Rules!${col}$4:${col}$13,MATCH($D{r},Rules!$A$4:$A$13,0))'
    out(ws,f'G{r}',f'=IF(OR($C{r}="",$D{r}=""),"",IFERROR(IF({ix("C")}="Business",WORKDAY($C{r},{ix("B")}+N($E{r}),Rules!$G$4:$G$23),$C{r}+{ix("B")}+N($E{r})),"Check rule"))','mmm d, yyyy')
    out(ws,f'H{r}',f'=IF(OR(NOT(ISNUMBER(G{r})),F{r}<>""),"",IF({ix("C")}="Business",IF(G{r}>=$B$4,NETWORKDAYS($B$4,G{r},Rules!$G$4:$G$23)-IF(NETWORKDAYS($B$4,$B$4,Rules!$G$4:$G$23)=1,1,0),-(NETWORKDAYS(G{r},$B$4,Rules!$G$4:$G$23)-1)),G{r}-$B$4))','0;-0;0')
    out(ws,f'I{r}',f'=IF(G{r}="",IF(A{r}="","","Needs a date and rule"),IF(NOT(ISNUMBER(G{r})),"Check the rule",IF(F{r}<>"",IF(F{r}<=G{r},"Decided on time","Decided late"),IF($B$4>G{r},"Overdue",IF(H{r}<=N({ix("D")}),"Due soon","On track")))))')
S=f'$I${r0}:$I${r1}'
answer(ws,'A2:J2',f'=IF(COUNT($G${r0}:$G${r1})=0,"Add your first permit below.",IF(COUNTIF({S},"Overdue")=0,"Nothing is overdue. ",COUNTIF({S},"Overdue")&" overdue. ")&COUNTIF({S},"Due soon")&" due soon. "&COUNTIF({S},"On track")&" on track. "&IF(COUNTIF({S},"Decided*")=0,"",TEXT(COUNTIF({S},"Decided on time")/COUNTIF({S},"Decided*"),"0%")&" of decisions were on time."))')
ws.row_dimensions[2].height=36;ws.freeze_panes='C7'
d=DataValidation(type='list',formula1='Rules!$A$4:$A$13',allow_blank=True);ws.add_data_validation(d);d.add(f'D{r0}:D{r1}')
num(ws,f'E{r0}:E{r1}',0,2000,'Use a number of days, 0 or more.')
for v,c in(('Overdue',PINK),('Decided late',PINK),('Due soon',GOLD),('On track',MINT),('Decided on time',MINT)):ws.conditional_formatting.add(f'I{r0}:I{r1}',CellIsRule(operator='equal',formula=[f'"{v}"'],fill=fill(c)))
ws.auto_filter.ref=f'A6:J{r1}'
wb.active=1;wb.save('x/G3C-permit-clock.xlsx')

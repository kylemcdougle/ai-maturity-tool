var out='';
EX={get:function(){return null},set:function(){}};
draw=function(){var t=[],sum=0;all('tbody tr').forEach(function(x){var c=x.querySelectorAll('input'),h=num(c[1])*num(c[2])/60;sum+=h;if(h>0)t.push([c[0].value.trim()||'Other work',h])});
 var have=num('tkH'),wk=num('tkU'),off=num('tkD'),mt=num('tkM2'),av=Math.max(0,wk*52-off*wk/5-(52-off/5)*mt),work=av>0?sum/av:0;
 var co=num('tkCo'),cp=num('tkCp'),fd=num('tkFd'),desk=av>0?(co*cp+fd)*52/av:0,need=Math.max(work,desk),door=desk>work,gap=need-have,g=num('tkR2'),grow=Math.max(work*Math.pow(1+g/100,3),desk),P=txt('tkP','[your city or county]'),K=num('tkK');
 t.sort(function(a,b){return b[1]-a[1]});
 $('tk1').textContent=work?fix(work,1):'?';$('tk2').textContent=desk?fix(desk,1):'?';$('tk3').textContent=need?fix(Math.max(0,gap+1),1):'?';
 var one=function(x){return fix(x,1)+(Number(x.toFixed(1))>1?' people':' of a person')};
 head(!need?'Add your numbers.':gap>.15?'You are short about '+one(gap)+'.':gap<-.15?'You have enough people, with about '+one(-gap)+' to spare.':'You have just enough people.');
 $('tkWh').textContent=!need?'':door?'Keeping the door open takes more people than the paperwork does. Lead with that.':'The work itself sets the number.';
 var e=$('tkE');e.textContent='';var n=Math.min(24,Math.ceil(Math.max(need,have)-.05));for(var i=0;i<n;i++){var l=el('li',have>=i+1?'ok':have>i?'pt':'no');l.appendChild(el('i'));e.appendChild(l)}e.setAttribute('aria-label',fix(have,1)+' people now, '+fix(need,1)+' needed');
 if(!need){out='';$('tkO').textContent='Your text will show up here.';return}
 var a=['PERMIT STAFF: WHAT IT TAKES',P,'','THE SHORT ANSWER','We need about '+fix(need,1)+' full-time people. We have '+fix(have,1)+'.'+(gap>.15?' We are short about '+fix(gap,1)+'.':''),
  'The paperwork, inspections and calls take about '+fix(work,1)+'.'+(desk?' Keeping the counter open while someone is out on inspections takes about '+fix(desk,1)+'. We need whichever is higher.':'')];
 a.push('','WHAT IF ONE PERSON IS OUT OR LEAVES?',have>=1?'We would have '+fix(have-1,1)+' to do a job for '+fix(need,1)+'.'+(desk>have-1?' On those days we would close the counter or put off inspections.':''):'[Add how many people you have.]');
 a.push('','WHERE THE TIME GOES');t.slice(0,5).forEach(function(x){a.push('- '+x[0]+': '+fix(x[1])+' hours a year, or '+fix(x[1]/sum*100)+'%')});
 a.push('','HOW WE COUNTED','The work: how many of each task we do, times the minutes each one takes. That is '+fix(sum)+' hours a year.');
 if(desk)a.push('The counter: open '+fix(co,1)+' hours a week with '+fix(cp,1)+(cp===1?' person':' people')+' there, plus '+fix(fd,1)+' hours a week out of the office.');
 a.push('One person: about '+fix(av)+' hours a year, after days off, meetings and training.');
 a.push('','IS THIS ONLY FOR NOW?',g!==0?'If work '+(g>0?'grows ':'drops ')+fix(Math.abs(g),1)+'% a year, we will need about '+fix(grow,1)+' people in three years.':'We expect about the same work for three years.');
 if(gap>.15&&K>0){a.push('','WHAT IT COSTS');if(gap>=.9)a.push('One more full-time person costs about '+cash(K)+' a year with benefits.');else a.push('We do not need a full-time person yet. About '+fix(gap,1)+' of a person costs '+cash(Math.round(gap*K/100)*100)+' a year. We could get there with part-time help, a shared person with another office or a contract inspector.')}
 a.push('','WHAT WE TRIED FIRST',txt('tkTr','[Add what you changed before asking, such as clearer checklists or fewer steps.]'));out=a.join(NL);$('tkO').textContent=out};
act('tkX',function(){return out},function(t){copy(t,$('tkO'))});act('tkR',function(){return out},function(t){word(t,'permit-staffing')});act('tkZ',function(){return out},function(t){printText(t,'Permit staff')});start('See my answer');

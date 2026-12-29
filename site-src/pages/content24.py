# The dark history of permits: a hub page and eight stories. python3 content24.py [check]
import sys,re
from kit import *
CHK='December 29, 2026'
L=lambda t,u:f'<a href="{u}">{t}</a>'
HUB='dark-history-of-permits'
S=[
dict(k='boston-molasses-flood-permit',art='molasses',h1='The molasses tank that was not a building',
 seo='Boston molasses flood: why the tank had no permit | G3C',desc='Boston had building rules in 1915. The tank that later flooded the North End with molasses slipped past them. One question to ask in your office.',
 ex='Boston had building rules. A tank that held 2.3 million gallons slipped right past them.',
 open='On January 15, 1919, about 2.3 million gallons of molasses burst out of a steel tank in Boston. Twenty-one people died. The city had a building department. It just did not count the tank as a building.',
 core=['The tank went up in 1915. The company filed plans for the concrete base. The tank on top was called a “receptacle,” so it did not need its own permit.',
 'The man running the project had no experience in building or engineering. The deal called for a full water test. The crew put in about six inches. The tank leaked from the start, and the company painted it so the leaks were harder to see.',
 'After the flood, 119 claims were joined into one case. It took three years to hear it all. An expert showed that the steel was thinner than the plans said.',
 'Boston then began to ask for the engineer’s math along with the plans.',
 'You may hear that Boston had no rules in those days. It did. The rules had a hole, and a huge tank fit right through it.'],
 close='This week, ask your counter staff one question: what do people build here that we do not call a building? Think of tanks, tall racks and big tents. Then check your permit report card. Which types never show up?',
 btn=('Make a permit report card','/permit-report-card/'),
 src=[L('The Great Boston Molasses Flood','https://www.nbcnews.com/news/us-news/great-boston-molasses-flood-1919-killed-21-after-2-million-n958326')+', NBC News, 2019. Dates, gallons, deaths, the “receptacle” rule and what Boston asked for afterward.',
  L('The Boston Molasses Flood','https://greatdisasters.co.uk/the-boston-molasses-flood/')+', Great Disasters. The plans for the base, the water test and the court case. This is a history site, not the court record.'],
 q='What do people build here that we do not call a building?',gap='The tank was called a “receptacle,” not a building.',chg='Boston began asking for the engineer’s math with the plans.',yr='1919',pl='Boston'),
dict(k='goat-gland-doctor-license',art='goat',h1='He lost his license, so he ran for governor',
 seo='The goat gland doctor who lost his license | G3C',desc='John Brinkley lost his Kansas medical license in 1930, ran for governor, then kept practicing in Texas. A true story for licensing boards.',
 ex='A doctor, some goats, a radio station and the longest way to win back a license.',
 open='John Brinkley put goat glands into men in Milford, Kansas, and said it made them feel young again. In 1930 the state took his medical license. His answer was to run for governor that same year.',
 core=['His diplomas were questionable. He got to work in Kansas through a deal between states that honored each other’s licenses.',
 'He also ran one of the first radio stations in Kansas. Listeners wrote in with their symptoms. He read them on the air and told them what to buy.',
 'In 1930 he lost his medical license and his radio license. The governor could help name a new medical board, so Brinkley wanted that job. Voters had to write in his name. He still got nearly 30 percent of the vote. He lost.',
 'Then he moved to Del Rio, Texas. He had a license there too, so he kept on treating patients. A strong radio station just across the border in Mexico carried his voice across the continent.',
 'Kansas had closed its door. Another state’s license held the next one open. He died broke in 1942.'],
 close='This week, pick five license holders who came from another state. Look for discipline in the states they left. Then write down who checks that, and how often. No one? Put it in your licensing board plan.',
 btn=('Start a licensing board plan','/licensing-board-system-plan/'),
 src=[L('John R. Brinkley','https://www.kansashistory.gov/kansapedia/john-r-brinkley/11988')+', Kansas Historical Society. Diplomas, the deal between states, the vote and his later years.',
  L('Brinkley, John Richard','https://plainshumanities.unl.edu/encyclopedia/doc/egp.med.006.html')+', Encyclopedia of the Great Plains, University of Nebraska. The 1930 dates, why he ran, and his Texas license.'],
 q='Who checks for discipline in the last state a license holder worked in?',gap='Kansas took his license, but his Texas license still worked.',chg='He ran for governor to win it back, and lost.',yr='1930',pl='Kansas'),
dict(k='yick-wo-laundry-permits',art='laundry',h1='The laundry permits that went to the Supreme Court',
 seo='Yick Wo v. Hopkins: the laundry permit case | G3C',desc='In 1885, San Francisco denied about 200 Chinese laundry owners and let about 80 others work. The permit case that still matters at the counter.',
 ex='About 200 owners were told no. About 80 were left alone. The rule never said why.',
 open='In 1885, San Francisco said no to about 200 Chinese laundry owners who asked to stay in their wooden buildings. About 80 owners who were not Chinese were left alone. The rule itself never mentioned race.',
 core=['On paper it was a fire rule. A laundry that was not in brick or stone needed the consent of the city’s board. Nearly every laundry in town was made of wood. The rule did not say what would earn a yes.',
 'One owner had washed clothes in the same building for 22 years. Fire officials had checked it in 1884 and found it safe. The health officer had passed it too. In 1885 the board still said no. He kept working, was fined $10, did not pay and went to jail.',
 'His case reached the Supreme Court in 1886 as Yick Wo v. Hopkins. The Court ruled for him. A law can look fair and still be illegal, it said, if officials apply it with “an evil eye and an unequal hand.”',
 'A rule with no test for yes leaves the choice to whoever holds the stamp.'],
 close='This week, pull last year’s denials for one permit type. Next to each, write the rule it missed. If two files look alike but got different answers, find out why. Our free messages help you put each reason in writing.',
 btn=('Write a clear reason','/permit-email-templates/'),
 src=[L('Yick Wo v. Hopkins, 118 U.S. 356','https://www.law.cornell.edu/supremecourt/text/118/356')+', U.S. Supreme Court, 1886. Every fact here comes from the Court’s own opinion. It says about 310 of the city’s 320 laundries were made of wood in 1880.'],
 q='Can two files that look alike get two different answers?',gap='The rule never said what would earn a yes.',chg='The Supreme Court said a fair-looking rule can still be used illegally.',yr='1886',pl='San Francisco'),
dict(k='cocoanut-grove-fire-inspection',art='grove',h1='It passed inspection eight days before the fire',
 seo='Cocoanut Grove fire: it passed inspection first | G3C',desc='A firefighter found the Cocoanut Grove nightclub satisfactory in November 1942. Eight days later a fire there killed 492 people. What to check now.',
 ex='An inspection found the club satisfactory. Eight days later, a fire there killed 492 people.',
 open='On November 28, 1942, a fire tore through the Cocoanut Grove nightclub in Boston and killed 492 people. Eight days before, a firefighter had inspected the club. He said he found everything satisfactory.',
 core=['The club’s legal limit was 460 people. The Boston Globe later put the crowd at more than 1,000. Exits were locked. A revolving door jammed. A big window that could have let people out was boarded up.',
 'The man who did the wiring had no license. He said the owner told him not to worry, because the owner was “in with the mayor.”',
 'Many people blamed a 16-year-old busboy who had lit a match to fix a light bulb. The fire commissioner’s report did not. It listed the cause as unknown.',
 'New rules followed. Exits had to be marked and easy to open. Decorations could not burn easily. Revolving doors were banned at first, then allowed with regular doors beside them.',
 'The inspection called the club satisfactory. The locked exits, the crowd and the wiring told another story. The paper and the building did not match.'],
 close='This week, pull five inspections that passed. Read only the notes. Can you tell what was checked? If not, agree on three things every note must say. Our one-minute brief on failed inspections shows how to start.',
 btn=('Read the inspection brief','/briefs/failed-building-inspection-records/'),
 src=[L('The deadliest disaster in Boston’s history','https://www.boston.com/news/history/2017/11/28/cocoanut-grove-fire-memorial-75-years/')+', Boston.com, 2017. The inspection, the crowd, the exits, the wiring and the new rules.',
  L('Report Concerning the Cocoanut Grove Fire','https://bostonfirehistory.org/wp-content/uploads/sites/51/2016/11/reportconcerningcocoanutgrovefire.pdf')+' (PDF), Boston Fire Commissioner, 1943. The cause and the locked doors. It counts 490 deaths. The count later became 492.'],
 q='Do our passing inspections say what was checked?',gap='An inspection found the club satisfactory. The man who wired it had no license.',chg='Marked exits, doors that open, and limits on what can burn.',yr='1942',pl='Boston'),
dict(k='wheeling-doctor-license-shooting',art='wheeling',h1='The medical license fight that ended in a shooting',
 seo='The medical license fight that ended in a shooting | G3C',desc='In 1891, a dispute over medical licensing ended with one West Virginia doctor dead and another on trial. What it says about denial letters today.',
 ex='Two doctors were as close as father and son. Then they fell out over licensing.',
 open='On March 7, 1891, two doctors met on a busy street in Wheeling, West Virginia. They had once been as close as father and son. One shot the other. They had fallen out over medical licensing.',
 core=['In the 1860s, no state made doctors get a license. Almost anyone could call himself a doctor. West Virginia changed that in the early 1880s. Its law set school standards and made it a crime to practice without a license. Historian James Mohr calls it the first one that truly worked.',
 'Dr. George Baird helped win a law that set up the state health board. He had also paid for young George Garrison to go to medical school. Garrison named his son after him. Both men later served on the board.',
 'Then they split over licensing. Baird insulted Garrison in public for about five years.',
 'In 1889 the Supreme Court backed West Virginia’s license law. Two years later Baird was dead and Garrison was on trial.',
 'A license decides who gets to earn a living. People do not take that as paperwork.'],
 close='This week, read your last five denial letters as if your own name were on them. Does each one say what was missing, how to fix it and how to appeal? Our letter game is good practice for the next one.',
 btn=('Play Say it like a person','/games/say-it-like-a-person/'),
 src=[L('Tell Me Mohr','https://cascade.uoregon.edu/winter2014/online-extras/tell-me-mohr/index.html')+', University of Oregon, 2014. An excerpt from James Mohr’s book Licensed to Practice. Every fact here comes from it. It does not say how the trial ended.'],
 q='Do our denial letters say what was missing, how to fix it and how to appeal?',gap='A new license law split the people who ran it.',chg='The law stood. The Supreme Court had backed it in 1889.',yr='1891',pl='Wheeling, West Virginia'),
dict(k='st-francis-dam-state-review',art='dam',h1='The dam the state did not have to check',
 seo='St. Francis Dam: the dam exempt from state review | G3C',desc='California had a dam safety law in 1917. The St. Francis Dam was exempt. It failed in 1928. Who checks the projects your own agency builds?',
 ex='California had a dam safety law. This dam was exempt from it.',
 open='Around midnight on March 12, 1928, the St. Francis Dam north of Los Angeles gave way. More than 400 people died. California had a dam safety law by then. This dam was exempt from it.',
 core=['The law dated from 1917. The man behind the dam was William Mulholland, an engineer for the city. No one outside had the power to review his design.',
 'The plan changed partway through. The dam grew from 185 feet to 205 feet tall, but the base was not made wider to match.',
 'On the last morning, the dam keeper called about leaks. Mulholland and his deputy came and looked for about 90 minutes. They were not very worried. The dam broke that night.',
 'A state commission later said the dam was poorly built on unstable ground. In August 1929, California set up a new dam safety program. Today it watches more than 1,250 dams.',
 'Mulholland had built other dams that lasted. Skill was not the whole story. His work on this one never had a second reader with the power to say no.'],
 close='This week, list the projects your own agency is building. For each, name one person outside the team who can say stop. Ask who looks again when the plan changes. Our project checkup asks the same of a software project.',
 btn=('Run the project checkup','/permit-system-lessons-learned/'),
 src=[L('A Regulatory Perspective on the St. Francis Dam Failure','https://damsafety.org/reference/regulatory-perspective-st-francis-dam-failure')+', Association of State Dam Safety Officials, 2009. The exemption. We read the summary, not the full paper.',
  L('St. Francis Dam case study','https://damfailures.org/case-study/st-francis-dam-california-1928')+', Association of State Dam Safety Officials. The height, the leaks and the last inspection.',
  L('History of California Dam Safety','https://water.ca.gov/Programs/All-Programs/Division-of-Safety-of-Dams/History')+', California Department of Water Resources. The commission’s finding and the 1929 program. Counts of the dead run from about 425 to more than 450.'],
 q='Who outside the team can say stop on the projects we build ourselves?',gap='A 1917 safety law existed. This dam was exempt.',chg='A state dam safety program, set up in August 1929.',yr='1928',pl='Southern California'),
dict(k='new-london-school-explosion-license',art='gas',h1='The gas line that no one could smell',
 seo='New London explosion: the law that made gas smell | G3C',desc='A 1937 school explosion in Texas led to a law that gas must smell and a law to license engineers. It started with a small change to save money.',
 ex='A school changed its gas line to save $300 a month. Two Texas laws came after.',
 open='On March 18, 1937, a shop teacher in New London, Texas, switched on a sander. Gas had filled the space under the school. It had no smell, so no one knew. Close to 300 students and teachers died.',
 core=['The school had changed its gas two months before. Until January, it bought gas from a utility. Then plumbers tapped a waste gas line from a gasoline company. It saved about $300 a month.',
 'It was not a secret. The school board and the superintendent knew and said yes. Homes, schools and churches in the oil field often did the same.',
 'The gas got out through a bad connection and built up under the floor. There had been signs of a leak on other days. No school official was found liable.',
 'Texas then passed two laws. One said gas must carry a smell that warns people. The other set up a state board to license engineers.',
 'The school was modern, and the district was rich. The danger came from a small change, made after the building was already in use.'],
 close='This week, list the changes an owner can make to a finished building without a call to your office. Start with gas, power and exits. Then write one page that says when to call, and hand it out.',
 btn=('Make a one-page checklist','/permit-application-checklist-maker/'),
 src=[L('New London School Explosion','https://www.tshaonline.org/handbook/entries/new-london-school-explosion')+', Handbook of Texas, Texas State Historical Association. The gas line, the cost, the leak and the smell law. It counts about 298 deaths.',
  L('New London School Explosion','https://www.tsl.texas.gov/lobbyexhibits/extraextra/newlondonschoolexplosion')+', Texas State Library and Archives. The engineer license law.',
  L('History of the board','https://pels.texas.gov/history.htm')+', Texas Board of Professional Engineers and Land Surveyors. The board’s start in 1937.'],
 q='What can an owner change in a finished building without calling us?',gap='A new gas line went in after the school was already open.',chg='Gas must smell, and Texas began to license engineers.',yr='1937',pl='New London, Texas'),
dict(k='triangle-fire-third-staircase',art='stairs',h1='The third staircase that was never built',
 seo='Triangle fire: the staircase that was never built | G3C',desc='An inspector asked for a third staircase in 1900. The city granted an exception. In 1911 the Triangle factory fire there killed 146 people.',
 ex='An inspector asked for one more staircase. The city granted an exception.',
 open='On March 25, 1911, fire broke out at the Triangle factory in New York. It killed 146 of about 500 workers. Almost eleven years earlier, a city inspector had asked for one more staircase.',
 core=['Each floor was about 10,000 square feet. The rules called for three staircases. The plans showed two. In May 1900 an inspector wrote to the architect that a third “should be provided.”',
 'The architect asked for an exception. The two staircases were far apart, he said, and the fire escape in back made it practically three. The city agreed. The inspector also wanted the fire escape to end somewhere safer than a skylight. The architect promised that it would reach the yard.',
 'On the day of the fire, workers on the ninth floor could not open the doors to one staircase. Many believed the doors had been locked. The fire escape bent under the people trying to get down. The fire trucks’ ladders were too short.',
 'New York then set up a commission to study factories, and new laws followed.',
 'One letter had turned a required staircase into a promise.'],
 close='This week, pull three exceptions your office has granted. Did the owner build what was promised? If the file does not say, start a list of promises with a date for each. Our permit clock can hold the dates.',
 btn=('Track dates with the permit clock','/permit-deadline-tracker/'),
 src=[L('Trap','https://trianglefire.ilr.cornell.edu/primary/testimonials/tf_trap.html')+', Cornell University, Kheel Center. The stair rule and the letters from 1900.',
  L('Asch building is completed','https://trianglefire.ilr.cornell.edu/supplemental/timeline/pages/asch_building.html')+', Cornell University. The exception.',
  L('Fire!','https://trianglefire.ilr.cornell.edu/story/fire.html')+', Cornell University. The day of the fire. The same site’s timeline lists the commission and the laws of 1911 to 1913.'],
 q='Did the owner build what was promised when we granted the exception?',gap='An exception replaced the third staircase with a fire escape.',chg='A state commission studied factories, and new laws followed.',yr='1911',pl='New York City'),
]
strip=lambda t:re.sub('<[^>]+>','',t)
def style(art):return f'<!-- wp:html -->\n<style>body.page.page{{--ph:url(/wp-content/uploads/2026/12/g3c-dark-{art}.webp);--px:100%;--py:50%;--pm:100%;--up:{.13 if art=='laundry' else .2}}}</style>\n<!-- /wp:html -->'
def story(s):
    i=S.index(s);nx=S[(i+1)%len(S)]
    b=style(s['art'])+'\n\n'+grp('\n\n'.join(p(x) for x in s['core']))
    b+='\n\n'+grp(h('Do this next')+'\n\n'+p(s['close'])+'\n\n'+btns([s['btn'],('All eight stories',f'/briefs/{HUB}/')]),bg='secondary')
    b+='\n\n'+grp(h('Sources',size='26px')+'\n\n'+ls(s['src'],size='16px')+'\n\n'+p(f'G3C wrote this with help from AI and checked the facts against the sources above on {CHK}. This is general information, not legal advice. See something wrong? <a href="/contact/">Tell us</a> and we will fix it.','16px')+'\n\n'+p(f'<strong>Next story:</strong> <a href="/briefs/{HUB}/{nx["k"]}/">{nx["h1"]}</a>'))
    return page(s['h1'],s['open'],b)
def hub(pid=0):
    q=f'''<!-- wp:query {{"queryId":901,"query":{{"perPage":24,"pages":0,"offset":0,"postType":"page","order":"asc","orderBy":"menu_order","author":"","search":"","exclude":[],"sticky":"","inherit":false,"parents":[{pid}]}},"className":"g3list"}} -->
<div class="wp-block-query g3list"><!-- wp:post-template -->
<!-- wp:post-featured-image {{"isLink":true}} /-->

<!-- wp:post-title {{"level":3,"isLink":true}} /-->

<!-- wp:post-excerpt {{"showMoreOnNewLine":false,"excerptLength":45}} /-->
<!-- /wp:post-template --></div>
<!-- /wp:query -->'''
    b=style('hub')+'\n\n'+grp(h('Pick a story')+'\n\n'+q,size='1100px')
    b+='\n\n'+grp(h('The hole in each rule, and what came after')+'\n\n'+p('In most of these stories there was already a rule, an inspector or a license. The trouble was a gap in it.')+'\n\n'+table(['Story','The gap','What came after'],[[f'<strong><a href="/briefs/{HUB}/{s["k"]}/">{s["pl"]}, {s["yr"]}</a></strong>',s['gap'],s['chg']] for s in S]),size='1000px',bg='secondary')
    b+='\n\n'+grp(h('Eight questions for your next staff meeting')+'\n\n'+p('One from each story. They fit an office of two or an office of two hundred. Pick one, not all eight.')+'\n\n'+ls([s['q'] for s in S],True)+'\n\n'+btns([('Eight more hard questions','/permit-office-hard-questions/'),('One-minute briefs','/briefs/')]))
    b+='\n\n'+grp(h('How we checked these',size='26px')+'\n\n'+p('Old disasters collect tall tales. One popular version of the molasses flood says that Boston had no rules at all. It did. Where good sources disagree, such as on the number of dead, we say so or leave the number out. Each story lists its sources.','16px')+'\n\n'+p(f'G3C wrote this series with help from AI and checked the facts on {CHK}. People died in most of these stories, so we kept the jokes out of those. This is general information, not legal advice. See something wrong? <a href="/contact/">Tell us</a> and we will fix it.','16px'),bg='secondary')
    return page('The dark history of permits and licenses','Eight true stories, about a minute each. A tank of molasses. A doctor with goats. A staircase that was never built. Each one ends with something to check in your own office.',b)
if __name__=='__main__':
    def syl(w):
        w=re.sub(r"[^a-z]","",w.lower())
        if not w:return 1
        n=len(re.findall(r'[aeiouy]+',re.sub(r'(?<![aeiouyl])e$|(?<=[^aeiouydt])ed$|(?<=[aeiouy][^aeiouy])es$','',w)));return max(1,n)
    def grade(t):
        sn=[x for x in re.split(r'[.!?:]+\s|\n',re.sub(r'(?<=\d),(?=\d)','',re.sub(r'\b(Dr|v|St)\.','\\1',t))+' ') if re.search('[a-z]',x)];w=re.findall(r"[A-Za-z0-9$'\-]+",t);return .39*len(w)/len(sn)+11.8*sum(map(syl,w))/len(w)-15.59
    wc=lambda t:len(re.findall(r"[A-Za-z0-9$][\w$,.’'\-]*",strip(t)))
    bad=0
    for s in S:
        a,b,c=wc(s['open']),wc(' '.join(s['core'])),wc(s['close']);t=' '.join([s['open']]+s['core']+[s['close']]).replace('’',"'").replace('“','').replace('”','')
        fk=grade(t);ok=25<=a<=40 and 120<=b<=160 and 25<=c<=50 and fk<=8 and len(s['desc'])<=155 and len(s['seo'])<=62
        bad+=not ok;print('OK ' if ok else 'BAD',s['k'],a,b,c,'grade',round(fk,1),'desc',len(s['desc']),'title',len(s['seo']))
        save('dark-'+s['art'],story(s))
    save('dark-hub',hub(int(sys.argv[1]) if len(sys.argv)>1 else 616));print('bad',bad)

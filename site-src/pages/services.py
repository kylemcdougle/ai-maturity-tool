# What I do (page 28): the building goes up while the page walks through the four parts of a project. python3 services.py
# The words are Kyle's page as it was on December 31, 2026. The part under the film comes from services.under.html.
import hashlib
import filmkit as F
from filmkit import a,stop
T=[0,.12,.32,.52,.74,.88,1]
STOPS=[
stop('hero',120,'Four parts of a big permit project, and a tool I built for each.','<p>Big technology projects are hard to steer from the inside. This is the work I focus on. Try the tools to see how I think.</p><p class="hint">Scroll to put up the building.</p>','h1'),
stop('wait',130,'Preparation before you buy','<p>Many agencies buy technology first and plan for improvement later. I map how the work gets done today, fix what can be fixed now and list what a new system must do.</p><div class="go">'+a('Check your readiness','/readiness-check/')+'</div>',i=' id="prepare"'),
stop('work',130,'Writing the request','<p>I turn needs into clear requirements and a request for proposal (RFP) that vendors can answer and a team can score.</p><div class="go">'+a('Try the RFP builder','/permit-software-rfp-builder/')+'</div>',i=' id="request"'),
stop('class',130,'Choosing a vendor','<p>I set up fair scoring, useful demos and side-by-side proposals. The decision stays with the agency.</p><div class="go">'+a('Score a demo','/score-permitting-software-demo/')+'</div>',i=' id="vendor"'),
stop('lunch',130,'Keeping big projects on track','<p>Once the project starts, I watch scope, schedule, cost and quality. Leaders get a plain view of what is on track, what is not and what needs a decision.</p><div class="go">'+a('Check a project','/permit-system-lessons-learned/')+'</div>',i=' id="track"'),
stop('done',210,'Then the doors open','<p>That is the day I work toward. See what I have built, or tell me what you are working on.</p><div class="go">'+a('See my portfolio','/portfolio/')+a('Contact me','/contact/',' o')+'</div>')]
def page():
    under=open('/home/claude/pages/services.under.html').read()
    i=under.index('<main id="page" class="wp-block-group">')+len('<main id="page" class="wp-block-group">')
    return under[:i]+'<!-- wp:html -->\n<style>'+F.css('clamp(38px,min(4vw,8.2vh),66px)','clamp(28px,8.2vw,46px)')+'</style>\n'+F.tour('Your town',T,STOPS)+'\n<!-- /wp:html -->\n\n'+under[i:]
if __name__=='__main__':
    t=page();b=t.encode();assert len(b)<65000;open('/home/claude/pages/p_services.html','w').write(t);print('services',len(b),hashlib.sha256(b).hexdigest())

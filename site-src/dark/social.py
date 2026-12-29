import json,re
B='https://g3c.io/briefs/dark-history-of-permits/'
P=[
('molasses','2027-01-15','boston-molasses-flood-permit',
 "108 years ago today, a tank burst in Boston. 2.3 million gallons of molasses. 21 dead.\n\nThe city had building rules. The tank was called a “receptacle,” not a building.\n\nWhat slips past yours?",
 "2.3 million gallons of molasses burst out of a Boston tank on January 15, 1919. Twenty-one people died.\n\nYou may hear that the city had no rules then. It did. But the tank was called a “receptacle,” not a building, so it did not need its own permit. It leaked from the start.\n\nWhat do people build in your town that nobody calls a building?",
 '#permitting #buildingsafety #boston #history #localgovernment',
 'Boston had building rules. This tank was not a “building.” 1919. It held 2.3 million gallons of molasses. Twenty-one people died. A riveted steel tank leaks molasses, with a stamp that says Not a building.'),
('goat','2027-01-22','goat-gland-doctor-license',
 "In 1930, Kansas took a doctor’s license. His treatment: goat glands.\n\nSo he ran for governor to get a new medical board. He won nearly 30% as a write-in.\n\nHe lost. Then he used his Texas license.",
 "A Kansas doctor lost his license in 1930. His treatment was goat glands. His next move was to run for governor.\n\nA governor could help name a new medical board. John Brinkley got nearly 30 percent of the vote as a write-in, and lost. Then he moved to Texas, where he still had a license.\n\nWho in your office checks for discipline in the last state a license holder worked in?",
 '#licensing #history #kansas #stategovernment #regulation',
 'He lost his license. So he ran for governor. Kansas, 1930. The goat gland doctor got nearly 30 percent of the vote. A goat in a doctor’s coat stands beside an old radio microphone, with a stamp that says Revoked.'),
('laundry','2027-01-29','yick-wo-laundry-permits',
 "In 1885, San Francisco denied permits to about 200 Chinese laundry owners. About 80 others were left alone.\n\nThe rule never mentioned race. The Supreme Court still ruled its use illegal.\n\nCould two like files get two answers from you?",
 "About 200 Chinese laundry owners in San Francisco were told no in 1885. About 80 owners who were not Chinese were left alone.\n\nIt was the same rule for the same kind of building, and it never mentioned race. It also never said what would earn a yes. In 1886 the Supreme Court said a rule that looks fair can still be used in an illegal way.\n\nPull ten denials. Is the reason written on every one?",
 '#permitting #history #civilrights #localgovernment #sanfrancisco',
 'One permit rule. Two very different answers. San Francisco, 1885. The Supreme Court ruled on it in 1886. Rows of small shirts: 200 red for owners told no, 80 green for owners left alone.'),
('grove','2027-02-12','cocoanut-grove-fire-inspection',
 "Eight days before the Cocoanut Grove fire killed 492 people in 1942, a firefighter inspected the club. He found it satisfactory.\n\nCan you tell from your notes what an inspector looked at?",
 "A Boston nightclub was inspected in November 1942 and found satisfactory. Eight days later, a fire there killed 492 people.\n\nThe club could legally hold 460. More than 1,000 people may have been inside. Exits were locked. The man who did the wiring had no license.\n\nPull five inspections that passed. Can you tell from the notes what was checked?",
 '#buildingsafety #firesafety #inspection #history #localgovernment',
 'It passed inspection eight days before the fire. Boston, 1942. The fire at the Cocoanut Grove killed 492 people. An exit door is held shut with a chain and padlock, with a stamp that says Satisfactory.'),
('wheeling','2027-03-05','wheeling-doctor-license-shooting',
 "In 1891, two West Virginia doctors met on a busy street. One shot the other.\n\nThey had been like father and son. They fell out over medical licensing.\n\nA denial letter is never just paperwork to the person who gets it.",
 "Two doctors met on a busy street in Wheeling, West Virginia, in March 1891. One shot and killed the other. They had fallen out over medical licensing.\n\nThe older man had paid for the younger one’s medical school. Their state had passed one of the first license laws that worked. They split over licensing.\n\nRead your last denial letter as if it had your name on it. Does it say how to fix the problem?",
 '#licensing #history #westvirginia #stategovernment #plainlanguage',
 'The license fight that ended in a shooting. Wheeling, West Virginia, 1891. Two doctors, once like father and son. A license to practice is torn in two.'),
('dam','2027-03-12','st-francis-dam-state-review',
 "99 years ago tonight, a dam north of Los Angeles failed. More than 400 people died.\n\nCalifornia had a dam safety law. This dam was exempt.\n\nWho can say stop on the projects your own agency builds?",
 "A dam north of Los Angeles failed on the night of March 12, 1928. More than 400 people died.\n\nCalifornia already had a dam safety law. This dam was exempt from it. During the work it grew 20 feet taller, but the base was not made wider to match.\n\nWho outside the team can say stop on the projects your own agency builds?",
 '#buildingsafety #engineering #history #california #publicworks',
 'The state did not have to check this dam. Southern California, 1928. More than 400 people died. A cracked concrete dam stands in a canyon, with a stamp that says Exempt.'),
('gas','2027-03-18','new-london-school-explosion-license',
 "90 years ago today, a Texas school exploded. Close to 300 students and teachers died.\n\nThe school had changed its gas line to save $300 a month. The gas had no smell.\n\nTexas then passed a law: gas must smell.",
 "A Texas school switched its gas line in January 1937 to save about $300 a month. The gas had no smell, and it leaked under the building. On March 18, close to 300 students and teachers died.\n\nTexas then passed a law that gas must carry a warning smell. It also began to license engineers.\n\nWhat can an owner change in a finished building without a call to your office?",
 '#buildingsafety #engineering #texas #history #permitting',
 'The gas line that no one could smell. New London, Texas, 1937. Close to 300 students and teachers died. A cracked gas pipe has a red valve and a tag that says No smell.'),
('stairs','2027-03-25','triangle-fire-third-staircase',
 "In 1900, a New York inspector asked for a third staircase. The city granted an exception.\n\nOn this day in 1911, a fire at the Triangle factory there killed 146 people.\n\nWhat was promised in your exceptions?",
 "A New York building inspector asked for one more staircase in 1900. The architect said the fire escape was as good as a third one. The city granted an exception.\n\nOn March 25, 1911, fire broke out at the Triangle factory in that building. It killed 146 people. The fire escape bent under those trying to get down.\n\nPull three exceptions your office granted. Was the promise kept?",
 '#buildingsafety #firesafety #history #newyork #localgovernment',
 'The third staircase that was never built. New York, 1911. The Triangle factory fire killed 146 workers. Two staircases stand beside the dotted outline of a third, with a stamp that says Exception granted.')]
if __name__=='__main__':
    out=[]
    for k,d,s,x,ig,ht,alt in P:
        X=x+'\n\n'+B+s+'/';tw=len(x)+2+23
        I=ig+'\n\nLink in bio: g3c.io, then Research, then One-minute briefs. Look for “The dark history of permits.”\n\n'+ht
        print(k,d,'X text+link as X counts:',tw,'raw',len(X),'IG',len(I),'first125:',I[:125].replace('\n',' / '))
        assert tw<=280 and len(ht.split())<=5
        out.append(dict(name=k,date=d,url=B+s+'/',x=X,instagram=I,alt=alt,picture=f'https://raw.githubusercontent.com/kylemcdougle/ai-maturity-tool/site-files/files/dark/p_dark_{k}.jpg'))
    json.dump(out,open('/home/claude/ai-maturity-tool/files/dark/posts.json','w'),ensure_ascii=False,indent=1)

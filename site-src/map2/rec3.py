# third batch + corrections, Dec 31 2026. Every link below was opened today or in an earlier run of this project.
R3=[];DROP={('Ossining','NY'),('La Porte','TX')}
def a3(g,s,k,sw,was='',since='',cost='',src=(),note=''):R3.append(dict(g=g,s=s,k=k,sw=sw,was=was,since=since,cost=cost,src=[list(x) for x in src],note=note))
OG='OpenGov';AC='Accela';TY='Tyler EPL (EnerGov)';CS='Citizenserve';SG='SmartGov';CP='Cloudpermit';GW='GovWell';CL='Clariti';OP='Oracle OPAL';TT='Tyler Technologies (product not named)'
HUD=('Federal survey, 2002','https://www.huduser.gov/publications/pdf/permitting_all_4_12_02.pdf')
a3('Honolulu','HI','City',CL,'POSSE, used since 1998','Live since August 4, 2025. The public name is HNL Build.','$5.6 million announced in March 2024. A June 2026 news story puts it at about $7.3 million.',[('News: Spectrum News, March 2024','https://spectrumlocalnews.com/hi/hawaii/news/2024/03/28/dpp-launches-new-software-to-improve-efficiency'),('News: Star-Advertiser, August 2025','https://www.staradvertiser.com/2025/08/05/hawaii-news/honolulu-dpp-launches-new-building-permitting-software/'),('News: WTOP, June 2026','https://wtop.com/national/2026/06/honolulu-building-permits-moving-faster-for-homes-slower-for-businesses/')])
a3('Cleveland','OH','City',AC,'','New public portal announced in January 2026','$1.15 million for the new portal',[('News: Government Technology, February 2026','https://www.govtech.com/biz/cleveland-looks-to-accela-permit-tech-to-boost-development')])
a3('College Station','TX','City',TT,'eTRAKiT','The council approved it on April 9, 2026','$1.32 million contract',[('News: Industry Insider, April 2026','https://insider.govtech.com/texas/news/college-station-approves-1-3m-contract-for-planning-permitting-software'),('News: Community Impact, April 2026','https://communityimpact.com/bryan-college-station/government/college-station-approves-13m-cloud-based-software-overhaul/')])
a3('Richland County','OH','County',OG,'','Starts January 11, 2027','$34,526 in 2026, then about $25,000 a year',[('County page','https://www.richlandcountyoh.gov/departments/buildingdepartment'),('News: Richland Source, July 2026','https://www.richlandsource.com/2026/07/28/richland-county-seeks-to-modernize-building-department-with-new-online-portal/')])
a3('Okeechobee County','FL','County',TT,'','Commissioners approved it on December 12, 2023','$225,000 to start, then $80,078 a year',[('News: Lake Okeechobee News, December 2023','https://southcentralfloridalife.com/stories/new-technology-to-make-it-easier-to-access-building-permits-and-information,62017')])
a3('Skagit County','WA','County',TY,'','Commissioners chose it in November 2022. We did not find a start date.','The county expected about $600,000 the first year, then about $130,000 a year',[('News: Skagit Valley Herald, November 2022','https://www.govtech.com/computing/software-upgrade-to-streamline-permitting-in-skagit-county-wash')])
a3('Sugar Hill','GA','City','CityView','An older system from the same company','Contract papers from January 2026','$151,127 to set up, then $51,183 a year',[('City contract paper, January 2026','https://cityofsugarhill.com/wp-content/uploads/2026/01/CityView-Software-Contract-Approval-.pdf')])
a3('Hollis','NH','Town',CP,'','The select board approved it on April 27, 2026','$8,000 to set up, then $8,500 a year',[('Town minutes, April 2026','https://www.hollisnh.gov/AgendaCenter/ViewFile/Minutes/_04272026-269')])
a3('Yavapai County','AZ','County',OG,CS,'Live since July 28, 2026','',[('County news','https://www.yavapaiaz.gov/Development-and-Permits/Development-Services/News')])
a3('Mecklenburg County','NC','County',AC,'POSSE for permits and EPM for plans','Land development moved on December 11, 2023','',[('County news','https://stormwaterservices.mecknc.gov/news/land-development-application-submittals-accela'),('County page','https://code.mecknc.gov/customer-tools/aca')])
a3('Kansas City','MO','City',TY,'KIVA, in a 2002 federal survey','In use. The public name is CompassKC.','',[('City page','https://www.kcmo.gov/?navid=256'),HUD])
a3('Charleston','SC','City',TY,'BluePrince','The city planned to open online applications in November 2017','',[('City flyer, 2017','https://charleston-sc.gov/DocumentCenter/View/15715/Energov-System-Flyer?bidId=')])
a3('Omaha','NE','City',AC,'A system the city built, in a 2002 federal survey','','',[('City page','https://planning.omaha.gov/applications/'),HUD])
a3('Sarpy County','NE','County',SG,'','','',[('County page','https://www.sarpy.gov/276/Online-Permitting')])
a3('Chesterfield County','VA','County',AC,'POSSE, in a 2002 federal survey','In use. The public name is ELM.','',[('County page','https://www.chesterfield.gov/1557/Enterprise-Land-Management-ELM'),HUD])
a3('Payson','UT','City',GW,'iWorQ','New permits since November 2, 2026','',[('City page','https://www.paysonutah.gov/334/Building-Permits-Inspections')])
a3('Collin County','TX','County',TY,'','Renewed in September 2026 for one more year','',[('County court order, September 2026','https://eagenda.collincountytx.gov/docs/2026/CC/202609257_3235/60811_996_-_60811.pdf')])
a3('Phoenix','AZ','City','SHAPE PHX (maker not checked)','KIVA and PDD Online','First part live June 2022. The last part went live in April 2026.','',[('City page','https://pddonline.phoenix.gov/'),('News: AZBEX, June 2022','https://azbex.com/local-news/phoenix-streamlines-permits-planning-development-processes/')])
a3('Nashville','TN','City','Cityworks','','In use when the council took up a contract in March 2024 to replace older versions','City auditors said in 2015 that the cost was still under the approved $5 million',[('Council committee agenda, March 2024','https://www.nashville.gov/sites/default/files/2024-03/Government-Operations-and-Regulations-Committee_3.19.pdf?ct=1710432065'),('City auditor report, August 2015','https://filetransfer.nashville.gov/Portals/0/SiteContent/InternalAudit/docs/FY2016/20150831CityworksInterimFinalReportIII.pdf')])
a3('Fairfield','CA','City',TY,'TRAKiT, used since 2014','Live since April 22, 2025. The public name is Fairfield BUILD.','',[('City news','https://www.fairfield.ca.gov/Home/Components/News/News/1626/14')])
# states
a3('Rhode Island state offices','RI','State',OG,'','State building office since June 27, 2016. Contractor board since June 24, 2020.','',[('State page','https://ribcc.ri.gov/forms-resources-and-e-permitting/statewide-e-permitting-portal')],'Most Rhode Island cities and towns share it.')
a3('Oklahoma Department of Labor','OK','State','Tyler State Regulatory Platform','Older systems','Announced August 2025. Online licensing was due in November 2026.','',[('State news, June 2026','https://oklahoma.gov/labor/newsroom/2026/odol-advances-digital-licensing-and-regulatory-modernization-eff.html')])
a3('Tennessee health licensing (Department of Health)','TN','State','Tyler Technologies (LARS)','','In use. The support contract runs from July 2026 to June 2029.','Up to $1,750,769 for three years of support',[('State contract paper, October 2026','https://capitol.tn.gov/Archives/Joint/committees/fiscal-review/contracts/2026/10-28-26/04.%20Health%20(Tyler%20Technologies,%20Inc.)%20Amend%201_91177_Redacted.pdf')])
a3('Virginia Board of Accountancy','VA','State','Evoke','MyLicenseOffice','Project from June 2024, planned to end September 2025','$1,458,785 is the latest estimate. It began at $972,800.',[('State project list, November 2025','https://www.vita.virginia.gov/media/vitavirginiagov/it-governance/quarterly-list-of-major-it-projects/pdf/November-2025-Quarterly-List-of-Major-IT-Projects.pdf')])
a3('Virginia health licensing (Department of Health Professions)','VA','State','Evoke','MyLicense','Planned. The project is listed for May 2027 to June 2031.','$14.5 million estimate',[('State project list, November 2025','https://www.vita.virginia.gov/media/vitavirginiagov/it-governance/quarterly-list-of-major-it-projects/pdf/November-2025-Quarterly-List-of-Major-IT-Projects.pdf')])
a3('Virginia environmental permits (DEQ)','VA','State',OP,'CEDS, an older system','Planned in the 2024 to 2026 technology plan','',[('State technology plan','https://www.vita.virginia.gov/media/vitavirginiagov/it-governance/agency-it-strategic-plans/2024-2026/ITSP_FY24-26_440_summary.pdf')])
a3('New Mexico Regulation and Licensing Department','NM','State','Salesforce','','Most license programs have moved. The public name is NM-PLUS.','',[('State plan for 2026','https://www.rld.nm.gov/wp-content/uploads/2025/12/NMRLD-2026-StrategicPlan-Final.pdf')])
a3('Massachusetts licensing (ABCC and professional licensure)','MA','State',AC,'Microsoft Access databases','Bought in 2012. This is from a 2014 report, so it may have changed.','',[('State report, 2014','https://www.mass.gov/files/documents/2017/09/27/2014TransitionReport.pdf')])
a3('Texas Department of Licensing and Regulation','TX','State','TDLR CORE (maker not checked)','Nine separate systems','Moving over one license type at a time','$32.9 million set aside by the state',[('State page','https://www.tdlr.texas.gov/core-info.htm'),('State budget paper, February 2025','https://www.lbb.texas.gov/Documents/HAC_Summary_Recs/89R/Agency%20452.pdf')])
a3('California Department of Consumer Affairs','CA','State','BreEZe (maker not checked)','','First boards went live in October 2013','$96 million estimate in January 2015, for half of the boards first planned. It began at $28 million.',[('State auditor report, February 2015','https://information.auditor.ca.gov/reports/summary/2014-116')])
a3('Ohio professional licensing (eLicense Ohio)','OH','State','Salesforce','CAVU','The state asked for bids on a pilot in 2015','',[('State bid paper, 2015','https://dam.assets.ohio.gov/image/upload/procure.ohio.gov/pdf/118762132015165526RFQOIT095-sup%201.pdf')])
# facts that fill gaps in older rows or fix the second batch: (government, state) -> fields
FIX={
('Saint Paul','MN'):dict(sw=TY,since='Live since September 17, 2025. The public name is PAULIE.'),
('Mohave County','AZ'):dict(sw=SG),
('North Bend','WA'):dict(since='New portal since October 19, 2026'),
('Hillsborough','NJ'):dict(since='Online permits since October 9, 2024'),
('Bryan','TX'):dict(since='Building permits since June 2023. The council approved it in June 2022.'),
('Cape Coral','FL'):dict(since='Live since about February 2022'),
('Jefferson City','MO'):dict(since='In use since fall 2026. Business licenses were added on November 16, 2026.'),
('Auburn','AL'):dict(since='Used since November 2017'),
('Danville','VA'):dict(was='CityView',since='The city asked for help moving over in spring 2020'),
('Vineyard','UT'):dict(since='Contract from October 1, 2023',cost='$37,186 the first year, then about $15,000 a year'),
('Lake Forest Park','WA'):dict(was=AC,since='The council approved it in May 2025',cost='$19,000 the first year, then $18,500 a year',src=[['City resolution, May 2025','https://www.cityoflfp.gov/Archive/ViewFile/Item/2517']]),
('Jamestown','IN'):dict(cost='$2,900 to set up, then $4,350 a year, in the price sheet'),
('Clinton','NY'):dict(cost='$5,000 a year with set-up included, in a 2023 price sheet'),
('Parma Heights','OH'):dict(since='On the council agenda May 8, 2023',cost='$7,000 to set up, then $20,000 a year, for the permit and code part'),
('Detroit','MI'):dict(since='In the council papers March 2015. The public name is eLAPS.',cost='$4,027,000 budgeted in March 2015'),
('Branson','MO'):dict(since='',src=[['City page','https://bransonmo.gov/309/Applications-Permits']]),
('Manhattan','KS'):dict(since='Live since June 29, 2026',src=[['City page','https://www.manhattanks.gov/3979/Online-Portal']]),
('Tukwila','WA'):dict(was='',src=[['City news','https://www.tukwilawa.gov/city-to-launch-new-smartgov-permitting-system-on-october-6/']]),
('Baltimore','MD'):dict(cost='$5,685,006 contract, approved in September 2023',src=[['City news on the switch','https://www.baltimorecity.gov/dhcd/news/baltimore-city-enhances-permits-application-process-system-transition-dates-announced'],['City comptroller, September 2023','https://www.baltimorecity.gov/comptroller/news-media/agenda-releases/2023-09-20-release-board-estimates-agenda'],['City help page','https://www.baltimorecity.gov/dhcd/building-permits-help-center/resolved-issues']]),
('Tredyffrin Township','PA'):dict(cost='$30,000 to set up, then $18,000 a year, in the 2024 proposal. The older system cost about $14,000 a year.'),
('Fort Bend County','TX'):dict(was='MyGovernmentOnline, used since 2015',add=[['County news, 2015','https://www.fortbendcountytx.gov/your-county/news/online-permitting-now-available']]),
('Montgomery County','VA'):dict(src=[['County news, January 2026','https://www.montgomerycountyva.gov/1/news/n/2026/01/05/montgomery-county-launches-new-online-permitting-system']]),
('Monroe County','FL'):dict(src=[['County page','https://www.monroecounty-fl.gov/1278/Online-Permitting-Services']]),
('Philadelphia','PA'):dict(src=[['City questions and answers','https://www.phila.gov/departments/department-of-licenses-and-inspections/eclipse-faqs/'],['City controller report, 2025','https://controller.phila.gov/wp-content/uploads/2025/08/CityController_LI_AuditReport_2025.pdf']]),
('New Hampshire professional licensing (OPLC)','NH'):dict(was='An older licensing system'),
('Wilton','CT'):dict(cost='$137,055 agreement'),
('Chicago','IL'):dict(was='Hansen, from the same company',since='In use in 2026, next to the older Hansen version'),
('Clark County','NV'):dict(was='HTE, in a 2002 federal survey',add=[list(HUD)]),
('Bernalillo County','NM'):dict(was='KIVA, in a 2002 federal survey',add=[list(HUD)]),
('Burlington','VT'):dict(was='Three small systems, in a 2002 federal survey',add=[list(HUD)]),
('Oklahoma City','OK'):dict(was='An out-of-date system, in a 2002 federal survey',add=[list(HUD)]),
('San Francisco','CA'):dict(was='A system the city built, in a 2002 federal survey',add=[list(HUD)]),
('Montgomery County','MD'):dict(add=[list(HUD)],since='In use in a 2021 state survey, and in a 2002 federal one. It may have changed.'),
('Polk County','IA'):dict(note='Used for air quality permits.'),
('Cape Elizabeth','ME'):dict(since='Launched May 2025',note=''),
('Selbyville','DE'):dict(since='Online licenses since January 2026',note='Used for rental and business licenses.'),
('Celina','TX'):dict(was='MyGov',since='New home permits since December 2025',note='The page also lists MyGov.'),
('Palo Alto','CA'):dict(note='A 2024 report said the city expected to ask for new bids in 2026.'),
}

# live checks made late on December 31 with the .gov search; st sets the status by hand
FIX2={
('Gorham','ME'):dict(since='The town said it was live in September 2026',src=[['Town news, September 2026','https://www.gorhammaine.gov/home/news/online-permitting-system-smartgov-now-live'],['Town page','https://www.gorhammaine.gov/code-division/pages/permit-applications']],st='live'),
('Milton','GA'):dict(since='Set to open on November 22, 2021. All building applications go through it now.',src=[['City page','https://www.miltonga.gov/government/community-development/building']],st='live'),
('Wilton','CT'):dict(since='Live since October 15, 2025',add=[['Town news, October 2025','https://www.wiltonct.gov/home/news/announcement-wiltons-building-department-regarding-new-online-permitting-and-licensing']],st='live'),
('Skagit County','WA'):dict(since='In use. Commissioners chose it in November 2022.',add=[['County page','https://www.skagitcountywa.gov/services/planning-and-building/']],st='live'),
('La Palma','CA'):dict(since='In use. The agreement was on the February 6, 2024 agenda.',add=[['City page','https://www.lapalmaca.gov/128/Permits-Inspections']],st='live'),
('Lake Forest Park','WA'):dict(since='New permits since July 1, 2025',add=[['City page','https://www.cityoflfp.gov/165/Permit-Center']],st='live'),
('Okeechobee County','FL'):dict(since='In use. Commissioners approved it on December 12, 2023.',add=[['County page','https://www.okeechobeecountyfl.gov/departments/community-development/building-department/online-permitting-and-inspections']],st='live'),
('Parma Heights','OH'):dict(since='In use. It was on the council agenda May 8, 2023.',add=[['City page','https://parmaheightsoh.gov/building-department/']],st='live'),
('Los Angeles County','CA'):dict(since='Public works permits since February 20, 2017. Approved in June 2014. The public name is EPIC-LA.',st='live'),
('Antioch','CA'):dict(cost='Up to $235,000 a year. A September 2026 memo put that budget year at $222,150.'),
('Chicago','IL'):dict(note=''),
('Santa Ana','CA'):dict(was='Paper'),
}
a3('Cherokee County','GA','County','CityView','','','',[('County page','https://www.cherokeecountyga.gov/dsc/building-permits-and-inspections/service-permits/')])

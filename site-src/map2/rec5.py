# fifth batch, January 1, 2027. Every link was opened today. "State guide, 2007" lists what towns ran in June 2007. "State grant list" gives the amount and year of a Massachusetts IT grant.
from rec3 import OG,AC,TY,CS,SG,CP,GW,CL,TT,HUD
R5=[]
def a5(g,s,k,sw,was='',since='',cost='',src=(),st='live',note=''):R5.append(dict(g=g,s=s,k=k,sw=sw,was=was,since=since,cost=cost,src=[list(x) for x in src],note=note,st=st))
MG=('State guide, 2007','https://www.mass.gov/doc/permittingguidesoftwareguidepdf/download');ML=('State grant list','https://www.mass.gov/info-details/community-compact-it-grant-recipients')
WG=('State grant news, 2024','https://www.commerce.wa.gov/commerce-awards-3-million-to-boost-housing-production-pipeline/')
PE='PermitEyes';o7=lambda x:x+', in a 2007 state guide';gr=lambda a,y:f'${a:,} state grant for online permits, fiscal year {y}'
a5('Jackson','MS','City',OG,'','In use. The city posts its 2026 permit counts from it.','',[('City page','https://jacksonms.gov/government/city-departments/planning-and-development/')])
a5('Wasilla','AK','City',CS,'','','',[('City page','https://www.cityofwasilla.gov/677/Administrative-Permits')],note='Used for planning permits.')
a5('Alexander City','AL','City','Cityworks PLL','','','',[('City page','https://www.alexandercityal.gov/building/page/permit-portal-pll')])
a5('Orange Beach','AL','City',CS,'','','',[('City page','https://www.orangebeachal.gov/182/Permit-Portal')],note='Business licenses and utilities use OpenGov.')
a5('Alameda','CA','City',AC,'Camino, for plan uploads','In use. All plan uploads moved to it on March 4, 2024.','',[('City page','https://www.alamedaca.gov/Departments/Planning-Building-and-Transportation/Apply-for-a-Building-Permit')])
a5('Woodinville','WA','City',AC,'','In use since 2018. In 2026 the city asked for bids on a new system.','The new system has a budget of $250,000 for the whole project',[('City bid request, June 2026','https://omwbe.wa.gov/bid-opportunities/rfp-ds-26-0001-permit-software-upgrade-project')])
a5('Anacortes','WA','City',SG,'','In use','$197,335 state grant to go digital, 2024',[('City page','https://www.anacorteswa.gov/1382/Permit-Applications-Documents'),WG])
a5('Lewis County','WA','County',SG,'','In use','$78,635 state grant to go digital, 2024',[('County page','https://lewiscountywa.gov/departments/community-development/building-inspections/'),WG])
a5('Brookline','MA','Town',AC,'','In use since at least 2007','',[('Town page','https://www.brooklinema.gov/187/Online-Permits'),MG])
a5('Amherst','MA','Town',OG,o7('Accela'),'In use','',[('Town page','https://www.amherstma.gov/1192/Permits-Inspections'),MG])
a5('Northampton','MA','City',OG,o7('GeoTMS'),'Live since June 29, 2026','',[('City page','https://www.northamptonma.gov/702/Building'),MG],note='It also serves the town of Williamsburg.')
a5('Barnstable','MA','Town',OG,'ViewPermit','In use','',[('Town page','https://barnstable.gov/departments/building/Online-Permit-Center.asp')],note='The state guide lists MUNIS there in 2007.')
R5[-1]['src'].append(list(MG))
a5('Brockton','MA','City',CS,'PeopleGIS','New permits since April 4, 2022',gr(136000,2021),[('City news, April 2022','https://brockton.gov/news/city-of-brockton-launches-e-permitting-system/'),ML])
a5('Pittsfield','MA','City',PE,o7('PG Govern'),'In use','',[('City page','https://www.pittsfieldma.gov/627/Public-Works-Engineering'),MG],note='All public works permits go through it.')
a5('Marlborough','MA','City',OG,o7('GeoTMS'),'In use',gr(15000,2016),[('City page','https://www.marlborough-ma.gov/513/Applications'),MG,ML])
a5('Mashpee','MA','Town',PE,o7('GeoTMS'),'In use',gr(70330,2018),[('Town page','https://www.mashpeema.gov/1470/Online-Permitting---PermitEyes'),MG,ML])
a5('Amesbury','MA','City',OG,o7('PG Govern'),'In use','',[('City page','https://www.amesburyma.gov/208/Residential-Commercial-Permits'),MG])
a5('Northborough','MA','Town',OG,o7('GeoTMS'),'Required for street, water and sewer permits since September 1, 2022','',[('Town page','https://www.northboroughma.gov/public-works/pages/online-permit-center'),MG])
a5('Montague','MA','Town',CS,o7('MGMS'),'In use','',[('Town page','https://montague-ma.gov/p/417/Building-Department-On-line-Permits'),MG])
a5('Needham','MA','Town',OG,'','Live since March 18, 2020',gr(23500,2020),[('Town page','https://needhamma.gov/227/Building-Department'),('Town launch note, 2020','https://www.needhamma.gov/1228/Easy-Permits'),ML])
a5('Bedford','MA','Town',PE,'','Live since June 8, 2020',gr(37700,2019),[('Town page','https://www.bedfordma.gov/172/Online-Permitting'),ML])
a5('Wellfleet','MA','Town',OG,'','Live since February 5, 2024',gr(190708,2023),[('Town page','https://www.wellfleet-ma.gov/356/All-Applications-for-Health-and-Conserva'),ML])
a5('Orleans','MA','Town',OG,'','In use',gr(9500,2022),[('Town page','https://www.orleansma.gov/191/Online-Permitting'),ML])
a5('Lunenburg','MA','Town',OG,'','In use',gr(40000,2017),[('Town page','https://www.lunenburgma.gov/180/Building-Department'),ML])
a5('Plymouth','MA','Town',OG,'','No paper since 2023',gr(100000,2022),[('Town page','https://www.plymouth-ma.gov/349/Inspectional-Services'),ML])
a5('Braintree','MA','Town',PE,'','In use',gr(109500,2024),[('Town page','https://www.braintreema.gov/621/Online-Permitting'),ML])
a5('Wrentham','MA','Town',OG,'','In use',gr(171613,2024),[('Town page','https://www.wrentham.gov/637/Online-Permitting'),ML])
a5('West Boylston','MA','Town','PermitLink','','','',[('Town news','https://www.westboylston-ma.gov/home/news/online-permitting-now-available-building-department-permits')])
a5('Arlington','MA','Town',OG,'','In use','',[('Town page','https://www.arlingtonma.gov/departments/inspectional-services')])
FIX5={
('Framingham','MA'):dict(was=o7('Accela'),add=[list(MG)]),
('Taunton','MA'):dict(cost=gr(150000,2021),add=[list(ML)]),
('Berkley','MA'):dict(cost=gr(45000,2026),add=[list(ML)]),
('Millis','MA'):dict(cost=gr(53000,2023),add=[list(ML)]),
('Polk County','IA'):dict(since='Supervisors awarded the contract on March 26, 2024',note='Used by public works and for air quality permits.',add=[['Board minutes, March 2024','https://www.polkcountyiowa.gov/umbraco/Api/BoardMinutesAttachmentsApi/GetAttachment?meetingId=2423&attachmentType=Minutes']]),
('Sacramento County','CA'):dict(note='To help pay, the county proposed raising its technology fee from 4.5% to 6.5% in 2025.',add=[['County fee notice, 2025','https://development.saccounty.gov/content/cd/us/en/building-permits-inspection/news/technology-fee-notice-2025.html']]),
('Ouray County','CO'):dict(note='A 4% technology fee on building permits helps pay for it.',add=[['County fee resolution, 2024','https://ouraycountyco.gov/DocumentCenter/View/20684/D-1-----2024-037-Revised-Land-Use-Fee-Schedule-FINAL']]),
}

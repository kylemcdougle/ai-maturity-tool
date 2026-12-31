# Where the 30 places come from

Window: permits **issued** December 1, 2025 through November 30, 2026, unless the row on the page says otherwise.
Days = issue date minus application date, calendar days. Middle wait = the smallest number of days that at least half the permits took, or less.
Read with the Apify page reader (`mcp__Apify__apify--web-fetch`, GET, `formats: ["text"], unwrap: true, _save_result_to_file: true`), because the shell cannot reach these sites.
Save each answer as `raw/NAME.txt`, then run `python3 final.py` (writes waits.json), `python3 plans.py` (writes plans.json), and `python3 ../pages/content27.py waits plans`.

The first 14 places were counted on December 25, 2026 and are kept as they were in `first14.html`:
Kansas City, Baton Rouge, Mesa, Austin, Norfolk, New Orleans, Cincinnati, Montgomery County MD, Chicago, Seattle, Los Angeles, Honolulu, San Francisco, New York City.
Austin was counted again on December 31 with this script: 2,141 permits, 24 / 49 / 240. Same as before.

The other 16, counted December 31, 2026. "W" below stands for the date window on the issue date field.

| Place | Address | Which permits | Dates used |
|---|---|---|---|
| Orlando | data.cityoforlando.net/resource/ryhf-m453 | application_type='Building Permit', worktype='New', plan_review_type='Residential 1/2' | processed_date, issue_permit_date |
| San Antonio | data.sanantonio.gov, "building-permits", current file (grouped by the two date columns) | 'Res New Building Permit' | DATE SUBMITTED, DATE ISSUED |
| San Marcos | smgis.sanmarcostx.gov .../Planning/CoSM_BuildingPermits/FeatureServer/0 | LANDUSE='Single Family', TYPE in ('New','New Residential') | APPLIED, ISSUED |
| Leon County | intervector.leoncountyfl.gov .../TLC_OverlayPermitsActiveTrends_D_WM/MapServer/4 | Jurisdiction='Leon County', PermitClass='Single Family Detached' | AppliedDate, IssuedDate |
| Alachua County | services1.arcgis.com/MiBZ4u97DWldovjI/.../BuildingPermitsCS/FeatureServer/0 | 'Building Permit', 'New Construction', then by the work description (see final.py) | ApplicationDate, IssueDate |
| Cape Coral | services1.arcgis.com/MZl3VrkZJOk1VhY4/.../Building_Permits/FeatureServer/0 | Work_Class 'BLD - Single Family' and 'BLD - Single Family Mastered' | APPLYDATE, ISSUEDATE |
| Miami-Dade County | services.arcgis.com/8Pc9XBTAsYuxx9Ny/.../miamidade_permit_data/FeatureServer/0 | BLDG, ResidentialCommercial='R', NEW, ProposedUse LIKE 'SINGLE FAM%', CategoryDescription1='BUILDING (COUNTY)', MasterPermitNumber='0000000000' (main permits only, no roof or pool permits) | ApplicationDate, PermitIssuedDate |
| Greensboro | gis.greensboro-nc.gov .../OpenGateCity/OpenData_HRES_DS/MapServer/2 | Residential, 'New Construction%', 'One Family Residence%' | EntryDate, IssuedDate |
| Wake County | services1.arcgis.com/a7CWfuGP5ZnLYE7I/.../BuildingPermits/FeatureServer/0 (two half-years) | 'Residential Building', 'New One- and Two-Family Dwelling' | APPLICATION_DATE, ISSUE_DATE |
| Raleigh | services.arcgis.com/v400IkDOw1ad7Yad/.../Building_Permits/FeatureServer/0 | permitclassmapped='Residential', workclass='New Residential Dwelling' | applieddate, issueddate |
| Nashville | services2.arcgis.com/HdTo6HJqh92wn4D8/.../Building_Permits_Issued_2/FeatureServer/0 (two pages) | 'Building Residential - New', 'Single Family Residence' | Date_Entered, Date_Issued |
| Virginia Beach | services2.arcgis.com/CyVvlIiUfRBmMQuu/.../Building_Permits_Applications_view/FeatureServer/0 | ConstructionType='Residential', WorkType='New', then "single family" in the description, no townhouses or duplexes. Dates are text, 2025/12/01 | ApplicationDate, IssueDate |
| Maricopa County | services.arcgis.com/ykpntM6e3tHvzKRJ/.../Building_Permits_(view)/FeatureServer/0 (three pages) | 'Building (Residential)', WorkClass 'New Construction' and 'Production' | ApplicationDate, IssuedDate |
| Olathe | arcgis.olatheks.org .../Public/ODP/MapServer/1 | everything in the layer (all 'Single Family'), minus one row marked TEST | APPLYDATE, ISSUEDATE |
| Sioux Falls | gis.siouxfalls.gov .../Data/Community/MapServer/3 | 'Residential Building', WORKCLASS LIKE 'New%Single Family%' | APPLYDATE, ISSUEDATE |
| Detroit | services2.arcgis.com/qvkbeam7Wirps6zC/.../bseed_building_permits/FeatureServer/0 | permit_type='New', proposed use one or single family, two garages left out | submitted_date, issued_date |

## Looked at and left out

- **Cleveland:** permits marked "New, One Family" are mostly described as alterations.
- **Anaheim:** all 93 new homes in the window were accessory homes in back yards.
- **Denver:** both dates are there, but the file does not explain its codes (STAT_CODE). Code 001 looks like single houses: 178 permits, 119 / 196 / 492. Ask the city before adding it.
- **Gainesville:** the file stops in February 2023.
- **City of Miami, DeKalb County GA:** no clean way to pick out houses.
- **Only an issue date in the public file:** Columbus OH, Mecklenburg County NC, Scottsdale AZ, Johns Creek GA.
- **Howard County MD:** has both dates (opendata.howardcountymd.gov, kvz2-j5cj), but the site did not answer on December 31. Worth another try.

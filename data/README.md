# Permit data from G3C

Files made on January 1, 2027. Free to use. Please name the source as "G3C, g3c.io/permit-data" with the date you downloaded it.

The files open in Excel, Google Sheets or any spreadsheet. Text is saved as UTF-8.

## How long permits take

**[permit-wait-times.csv](permit-wait-times.csv)**, 30 rows. The middle wait for a new-home permit in 30 places. It is our own math from 27,131 public permit records.

| Column | What it means |
|---|---|
| `place` | City or county |
| `state` | Two letters |
| `middle_wait_days` | Half of the permits took this many days or less, from application to permit |
| `fastest_quarter_days_or_less` | The fastest quarter took this many days or less |
| `slowest_tenth_more_than_days` | The slowest tenth took more than this many days |
| `permits_counted` | How many new-home permits we counted |
| `note` | What to know before you compare this place |
| `source` | The public record we counted |

**Know the limits:** Some samples are small. San Francisco has only 22 permits in it and New York City has 26. The Kansas City and Honolulu records are older. Each office starts its clock in its own way.

[See the ranking](https://g3c.io/permit-wait-times/)

## State permit deadline laws

**[permit-deadline-laws.csv](permit-deadline-laws.csv)**, 35 rows. What 35 states say about late permits. We read each law twice.

| Column | What it means |
|---|---|
| `state` | State |
| `covers` | Who and what the law covers |
| `deadline` | How long the office has |
| `clock_starts` | What starts the clock |
| `if_late` | What the law says happens on a miss |
| `law` | The law |
| `source` | Link to the law |

**Know the limits:** A state that is not in the file was not checked. That does not mean it has no law. Laws change, so open the link before you rely on a row.

[See the map](https://g3c.io/permit-shot-clock-laws/)

## Late-permit penalties, before and after

**[permit-penalty-study.csv](permit-penalty-study.csv)**, 38 rows. The middle wait for a new-home permit, the year before and the year after three states added a penalty. Ten places had the penalty. The other rows are places that did not, in the same months.

| Column | What it means |
|---|---|
| `state_with_the_penalty` | The state that added a penalty |
| `penalty_started` | The first day of the penalty |
| `place` | City or county |
| `group` | New penalty, or no new penalty (the comparison) |
| `permits_year_before` | Permits counted, year before |
| `middle_wait_before_days` | Middle wait, year before |
| `slowest_tenth_before_more_than_days` | The slowest tenth took more than this, year before |
| `permits_year_after` | Permits counted, year after |
| `middle_wait_after_days` | Middle wait, year after |
| `slowest_tenth_after_more_than_days` | The slowest tenth took more than this, year after |
| `change_in_middle_wait_days` | After minus before. A minus sign means faster |
| `usual_swing_low` | How far the change could move just from one month to the next, low end. We drew whole months again at random 2,000 times and kept the middle 90% |
| `usual_swing_high` | The same, high end. If low is below zero and high is above zero, the change may be nothing special |
| `middle_wait_two_years_before_days` | Middle wait two years before, when we have it |
| `source` | The public record we counted |

**[permit-penalty-study-counts.csv](permit-penalty-study-counts.csv)**, 42,651 rows. The counts behind the study, so you can run it again.

| Column | What it means |
|---|---|
| `place` | City or county |
| `application_month` | Month the application came in |
| `days_to_permit` | Days from application to permit |
| `permits` | How many permits took that many days |

**Know the limits:** It shows what happened, not what caused it. The waits include days when the applicant was fixing plans. Ten places is a small group.

[Read the study](https://g3c.io/do-penalties-make-permits-faster/)

## Which government uses which software

**[permit-software-by-government.csv](permit-software-by-government.csv)**, 384 rows. 384 cities, counties, towns and state offices, and the permit or license software each one uses.

| Column | What it means |
|---|---|
| `government` | City, county, town or state office |
| `state` | State |
| `kind` | City, county, town or state |
| `people_2020_census` | 2020 Census count, blank for state offices |
| `software` | The product in use or bought |
| `status` | In use, bought or planned, or from an older record |
| `used_before` | The system before it, if we found one |
| `started` | When it went live or was approved |
| `price` | What a public record or news story says it cost. Terms differ, so read the source. |
| `note` | Anything else worth knowing |
| `source` | The main page or record |
| `more_sources` | Other links, split by a semicolon |

**Know the limits:** This is not market share. It shows what we could prove. Some governments use more than one product. A blank means the pages we read did not say.

[See the map](https://g3c.io/permit-software-map/)

## Grants for permit systems

**[permit-software-grants.csv](permit-software-grants.csv)**, 102 rows. 102 state grants that helped pay for a permit or code enforcement system, in Massachusetts, Washington, New York and Colorado.

| Column | What it means |
|---|---|
| `place` | City, town, county or group that got the money |
| `state` | Two letters |
| `people_2020_census` | 2020 Census count, blank for shared projects |
| `amount_usd` | How much the state gave, in dollars |
| `year` | Year of the grant |
| `year_type` | Calendar year, or the state budget year (fiscal year) |
| `program` | Name of the grant |
| `what_it_paid_for` | What the state says the money was for |
| `source` | Link to the state list or notice |

**Know the limits:** A grant is what the state gave, not the full price. Other states may have grants we did not find. We did not look at the places that asked and lost.

[Find a grant](https://g3c.io/permit-software-grants/)

## What official reviews found

**[permit-project-reviews.csv](permit-project-reviews.csv)**, 9 rows. 9 public reviews of permit and license projects, from 2015 to 2026.

| Column | What it means |
|---|---|
| `place` | Who ran the project |
| `state_or_country` | Where |
| `record` | The official record |
| `year` | Year of the record |
| `what_it_says` | One or two facts from it |
| `source` | Link to the record |

**Know the limits:** Auditors look for problems, and most reports describe a past moment. Nine records are not a study.

[Read the lessons](https://g3c.io/permit-system-lessons-learned/)

## Questions

**How did you measure the wait?** We counted calendar days from the application date to the issue date for new homes. Then we found the middle number. The days include time when the applicant was fixing plans, because most records do not split that out. The address and the filter for every place are in [SOURCES.md](https://github.com/kylemcdougle/ai-maturity-tool/blob/site-files/site-src/waits/SOURCES.md).

**Is my city missing?** Send a link to the public records to g3c@g3c.io.

This is general information, not legal advice.

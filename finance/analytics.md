---
id: finance.analytics
domain: finance
depends_on: [finance.books, organization.firm]
produces: [report semantics, dimensional filters, period comparisons and disclosure control]
---
# Payroll analytics and reconciliation explorer

Reports answer distinct operational questions. “What did we earn in May?”, “What was paid in May?”, “How much funding do we need next week?” and “What did we report for May?” must not silently share a date axis. Every report starts from a named projection, a set of entitled scopes and an immutable watermark. The report title displays the selected basis and the corrections mode. Users can follow an amount back to source evidence only where their grant permits.

## Fact grains and date axes

| Projection | Row identity | Canonical date | Monetary basis |
|---|---|---|---|
| Earned compensation | approved earning component and service allocation | performed interval | earned amount including approved adjustments attributable to that work |
| Payroll register | statement occurrence, component and version | approved check date | committed payroll including prior-paid and noncash disclosures |
| Payment application | actual external movement and obligation allocation | provider effective date | net settled amount after returns |
| Cash forecast | unresolved instruction, funding party and expected debit | planned source debit date | confirmed or proposed exposure with uncertainty label |
| Tax reconciliation | authority, liability period and component | authoritative tax reporting date | recognized basis, withholding, deposit and amended amount |
| Benefit reconciliation | covered member, payer share and coverage month | provider service period | carrier amount, payroll deduction, subsidy and applied credit |
| People snapshot | employment interval at one instant | employer-local observation date | headcount, job attributes and employment status without monetary implication |
| Time and utilization | normalized work interval | worksite local date or reviewed workweek | exact paid, worked and scheduled seconds |
| Accounting | journal and posted line | ledger posting date | actual posted debit or credit with dimension and source |

Payment applications are many-to-many. A statement can have multiple deposits and a bank draw can fund several obligations. Aggregate from the native grain first. Join summaries by stable key, never multiply line details across independent child collections. Example a statement with two work lines, three tax components and two bank distributions cannot be joined as twelve wage observations. Compute earnings once across two lines, taxes once across three and payment coverage once across two before attaching the statement totals.

Every projection row carries amount sign, currency, measurement unit, source kind, material generation, fact status, relation to predecessor, effective instant, measured interval and latest observed watermark. An aggregate includes distinct underlying object count, included amount, excluded amount when known, unresolved count, coverage end and stale sources. “No data” differs from a measured zero. Show missing provider feeds as coverage gaps and leave obligation totals unresolved.

## Filter contract

A query selects employer set, display timezone, date basis, time interval, comparison interval, permitted roles, departments, job codes, work locations, work groups, engagement class, statutory authorities, included source statuses, correction mode, dimensions, metrics and optional reporting currency. Reject incompatible filter combinations explicitly. A tax form query cannot accept a restaurant tip category without a confirmed component mapping. An unrecognized provider status belongs in an unclassified section and blocks a falsely complete result.

Resolve effective dimensions from the source snapshot at event time by default. A worker moving departments does not transfer previously earned compensation into the new department. An optional organizational restatement view may use a named revised dimension mapping. Label it as a management view and preserve original booked values. A dimension carrying no mapping is a visible Unknown row. Aggregate totals must include that row unless excluded by a deliberate filter with clear count.

Use half-open date intervals. Convert each employer's local civil boundary separately before combining. A cross-zone portfolio report can instead choose a shared UTC observation window. Display the chosen conversion and included venue dates. Use the same selection for visible totals and file export. Saved views retain the filter definition, not the access rights or a permanent copy of earlier values. Resolve current permissions on every use.

## Calculation dictionary

* Register gross follows the [statement bridge](../payroll/calculation.md). Additional new cash wage excludes prior-paid amounts. Noncash remuneration remains identified. A prior expense registered for tax reporting should not create a second expense in business-cost measures.
* Employee take-home uses net due on statements. Actual received uses confirmed applications minus returns, with already paid and report-only amounts separately displayed. A partially returned payment changes received, not original take-home.
* Company cost uses wage and expense recognition plus employee-related employer obligations and approved direct assessments, excluding purely transferred employee deductions. Show benefit contributions paid outside the provider separately from amounts funded through it. Compare projected treasury requirement to actual bank draw only when coverage and fee profiles match.
* Effective hourly labor cost divides eligible recognized labor expense by eligible worked seconds and multiplies by 3600. Display whether leave or employer burden is included. When hours are missing or zero the value is unavailable. Do not substitute salary contracted hours for observed hours without an explicitly labeled assumption.
* Active employment count at instant t counts service intervals containing t with applicable employment states, deduplicated by employment ID. Unique people counts use verified person bindings only within entitled scope. A concurrent second job increases only the assignment count.
* Average headcount over a civil date range is the sum of end-of-local-day active counts divided by number of included dates. A departure metric uses fully effective service ends in the interval divided by this mean, with chosen voluntary or all-separation filter. A zero mean returns unavailable and raw counts.
* Time-off utilization uses consumed units over available units under a specified plan and horizon. Always expose earned, carried, adjusted, expired and outstanding reservation components. Do not compare leave plans denominated in days without converting by worker-specific schedules.
* Approval lag is elapsed difference between submission and decision. A returned version closes its own measurement. Distinguish provider processing time, internal waiting and total deadline lead. Quantile p uses ordered completed durations and rank ceiling(p×n), with sample count and unresolved tasks displayed separately.
* Contractor service expense and actual contractor payout use separate ledgers. A reimbursed expense appears only once in a combined people-cost view. Never mix source and converted foreign amounts.

For percentage changes compare current minus prior divided by absolute prior. Preserve signed direction. A prior zero and positive current is new. Prior zero and negative current is a new credit or reduction. Both zero is unchanged. Suppress a percentage without a meaningful denominator. Render at one decimal with exact unrounded comparisons underneath. State the precision of every displayed rate. Sum the underlying booked inputs.

## Variance decomposition

When comparing two regular payrolls, align by verified employment and recurring component identity. Separate continuing, newly paid, no longer paid, off-cycle and excluded records. Show count and amount for each class. For an hourly line with previous duration h₀ and rate r₀, current h₁ and r₁, compute time contribution (h₁−h₀)r₀, rate contribution h₁(r₁−r₀), and final rounding difference. Use consistent time units. This deterministic attribution assigns the interaction to the rate term. Report a newly introduced basis as a separate component.

Example 40 hours at 2000 compared with 43 hours at 2200 gives base difference 14600. Time contributes 6000 and rate contributes 8600. An incremental 3300 premium is reported separately. Employee taxes, benefit and order changes then bridge gross difference to net difference. If the periods contain different numbers of paid days, show actual totals alongside a separate comparable-per-day view. Never normalize the operational debit instruction.

For a salary comparison display calendar denominator changes, service fraction differences, new compensation, leave adjustments and one-time payments. Preserve residual as explicitly unexplained until mapped. A reviewer may annotate an anomaly but cannot rewrite a payroll fact through an analytics screen. A repeated unresolved variance links to provider, source and owner task.

## Corrections and historical snapshots

Original issued mode selects the original effective record as issued at the close watermark. As-known mode folds only corrections observed by a selected historical cutoff. Corrected mode folds the accepted chain through current watermark and displays both the original and delta. Cash mode includes actual money on actual dates independently. A paid $100 supplemental adjustment pertaining to January but delivered in March appears in January's corrected economic view and March cash movements. It cannot be counted again by summing those two reports.

Reproduce a report by storing query definition, authorization coverage, source high-water marks, rate and calendar versions, metric definition release and row references. A historical replay still applies current disclosure permissions. Where visible scope decreased, label the new rendition as reduced coverage and do not disclose the previously larger metric by subtraction. A signed financial certificate remains independently protected.

## Distribution safeguards

Grant sensitive payroll reporting separately from broad people metrics. For aggregate audiences define minimum cohort, permitted dimensions, contribution rules and complementary suppression before release. A cohort threshold by itself is not sufficient when a single excluded record can be calculated from a parent total. Suppress small children and enough complementary measures to avoid straightforward subtraction, or restrict to approved published aggregates. Block unrestricted overlapping filters and repeated exports for anonymous survey analytics. Do not market these controls as a mathematical anonymity guarantee.

A scheduled report identifies the exact recipient subjects or an approved group, intended purpose, allowed sections, cadence, delivery time zone and expiration. Re-evaluate membership, employment status, report permissions and source freshness each occurrence. On missing source or weakened coverage send a redacted failure notice unless recipient explicitly accepted partial data. Use scoped portal links, never unrestricted payroll attachments. Keep delivery evidence without duplicating individual amounts in logs.

## Explorer wireframes

~~~text
[Report library] Payroll | Tax | Cash | Benefits | Labor | People
Employers [v]  As of [date]  Basis [v]  Corrections [v]
Coverage 8/9 sources   Unknown dimension 3 rows   [Inspect]
[Trend] [Variance bridge] [Table] [Save view] [Schedule]
~~~

A new user sees granted report families and an explanation of unavailable comparisons. A partial result shows affected scopes before the total. Date-basis changes relabel every chart. A revoked filter is removed with explicit notice and reauthorization, never silently broadened.

~~~text
[Variance] Previous   Time   Rate   Other   Current
Team > Worker > Component > Source > Applied correction
[Show units] [Compare source versions] [Open issue]
[Export preview] Fields / Date basis / Redaction / Recipients
~~~

A manager with aggregate-only rights stops at permitted depth. Exact underlying amounts are never embedded in hidden chart data. A source that cannot be disclosed shows a documented review route. Unresolved accounting difference opens the appropriate posting or provider case and preserves the report snapshot.

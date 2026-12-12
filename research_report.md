# Fatigue Analysis: Research Outline

## Research question

How are self-reported sleep duration, perceived school workload, entertainment screen time, and study-break frequency associated with self-reported daytime fatigue among secondary-school students?

The project aims to build a transparent educational tool that describes students' self-reported answers. It is not designed to diagnose a health condition, measure clinical fatigue, or identify causes.

## Proposed study design

**Proposed design:** a school-approved, non-interventional, cross-sectional questionnaire. This is a draft plan and must be reviewed by the school and the project supervisor before recruitment or data collection.

- **Target population:** secondary-school students. The exact grades and age range are **TBD with the school supervisor**.
- **Planned sample size:** **TBD with the supervisor** after considering the eligible student population, available time, and the intended descriptive/exploratory analysis. No statistical-power claim is made at this stage.
- **Inclusion criteria:** students within the school-approved grade/age range who receive the approved study information and provide the required consent/assent. Exact criteria are **TBD**.
- **Exclusion criteria:** responses outside the approved eligibility criteria or questionnaires that do not contain the fields needed for the planned analysis. Exact rules are **TBD**.
- **Recruitment:** a voluntary, school-approved invitation. Participation must not affect grades, relationships with teachers, or access to school activities. The recruitment wording and procedure require school approval.
- **Study period and survey window:** **TBD with the supervisor**. The app currently asks respondents to think about the previous seven days to make the recall period more consistent.

No real student data collection has started. These planning items are not approvals and must not be presented as completed procedures.

## Variables and questionnaire

The questionnaire contains five self-report questions:

1. `sleep_band`: usual sleep duration on a school night during the previous seven days.
2. `workload_level`: perceived school workload during the previous seven days, rated from 1 to 5.
3. `screen_band`: entertainment screen time on a typical school day during the previous seven days, excluding screen time for schoolwork.
4. `break_frequency`: how often the student took a break during longer study sessions in the previous seven days, rated from 1 to 5. Higher values mean less frequent breaks.
5. `fatigue_frequency`: how often the student felt tired during the school day in the previous seven days, rated from 1 to 5. Higher values mean more frequent self-reported tiredness.

The break-frequency response anchors are clarified as proportions of longer study sessions (almost every session, more than half, about half, less than half, or none). No fixed break duration is prescribed.


### Optional reflection prompts (not research variables)

The user interface also offers three optional prompts for individual reflection: the time of day when the respondent most notices lower energy, what most often interrupts study focus, and which small adjustment seems easiest to try. These prompts are clearly separated from the five core questions. Their answers are not scored, passed to the scoring function, stored in the local database, included in reports, or used in any planned statistical analysis. They do not change the research question, operational definitions, or core instrument. Any future proposal to use these answers as research data requires a documented amendment and supervisor/school review before collection.

## Scoring shown by the application

Each routine factor receives a separate rule-based score from 0 to 2:

| Factor | Answer | Score |
|---|---|---:|
| Sleep | Less than 7 hours | 2 |
| Sleep | 7 to less than 8 hours | 1 |
| Sleep | 8 to 10 hours | 0 |
| Sleep | More than 10 hours | 1 |
| Workload | 1–2 | 0 |
| Workload | 3 | 1 |
| Workload | 4–5 | 2 |
| Entertainment screen time | Less than 2 hours | 0 |
| Entertainment screen time | 2–4 hours | 1 |
| Entertainment screen time | More than 4 hours | 2 |
| Study breaks | Always or often (1–2) | 0 |
| Study breaks | Sometimes (3) | 1 |
| Study breaks | Rarely or never (4–5) | 2 |

The **more-than-10-hours sleep category currently receives 1 point by project rule**. This is a design choice in the current table. It has not been clinically validated, and the project does not claim that it represents a health risk. Its rationale should be reviewed with the school supervisor before interpreting or changing the scoring.

The fatigue-frequency score is calculated only from the fifth answer:

```text
fatigue_score = fatigue_frequency - 1
```

This produces a score from 0 to 4, with labels `lower` (0–1), `moderate` (2), and `frequent` (3–4). It is a transformed self-report frequency answer, not a medical severity index.

The app selects up to two possible factors from the four routine-factor scores. Zero scores are omitted; non-zero scores are ranked highest first. Ties follow the fixed order sleep, workload, screen time, then breaks. This is a deterministic application rule, not a statistical association test. Equal scores do not mean one factor is stronger than another.

## Proposed statistical analysis plan

If an approved dataset becomes available, the proposed exploratory analysis is:

1. Report the number of eligible complete responses (`N`) and the amount of missing/incomplete data.
2. Describe the distributions of sleep, workload, screen time, breaks, and fatigue-frequency responses using counts and percentages. For ordinal variables, include medians and interquartile ranges when appropriate.
3. Explore the association between each routine variable and `fatigue_frequency` using **Spearman's rank correlation**. The analysis should use the original ordinal questionnaire responses, not the app's rule-based factor scores.
4. Report the number of paired observations and Spearman's rho for each comparison. Any p-values or inferential claims require supervisor review; they must not be treated as evidence of causation. The four exploratory comparisons and any multiple-testing considerations should be specified with the supervisor before analysis.
5. Present results with limitations and avoid implying that a correlation identifies a cause.

Coding direction must be stated when reporting results:

- `workload_level`: higher = higher perceived workload.
- `screen_band`: higher category = more entertainment screen time.
- `break_frequency`: higher = less frequent breaks (reverse direction compared with the everyday meaning of taking breaks).
- `fatigue_frequency`: higher = more frequent self-reported tiredness.
- `sleep_band`: categories are ordered by reported duration, but the project's point assigned to the more-than-10-hours group is a design rule and should not be read as a validated health gradient.

The app's 0–4 fatigue score and factor scores are intended for transparent feedback to an individual. They are not substitutes for this separate statistical analysis.

## Ethics, consent, and data management

**Real data collection has not started.** Before collecting responses from students under 18, the school and research supervisor must approve the protocol. Parent or guardian consent and student assent must be obtained where required, along with any other school or local requirements.

- Participation must be voluntary and must not affect school grades or relationships.
- Do not collect names, email addresses, class identifiers, or other direct identifiers unless the approved protocol specifically requires them and explains why.
- Each visitor's personal history is stored in IndexedDB within that visitor's browser profile and the application's site origin. Detailed records are not written to a shared SQLite database on the Streamlit server.
- Browser history is not an account, does not synchronize across browsers/devices, and may be visible to anyone who can use the same browser profile. Clearing browser/site data may delete it. This is a personal convenience feature, not an approved research-data collection platform.
- Detailed responses are automatically removed after 7 days; daily summaries are retained for 30 days. Cleanup runs when the application opens and its browser component accesses IndexedDB; it does not run while the browser is closed.
- The current questionnaire response is sent to the Streamlit Python process for scoring and result generation. Previously saved history is read and rendered in the browser and is not sent back to Python merely to display the history screen.
- The research dataset, if approved, must be managed separately under the school's approved storage, access, retention, and deletion policy. A future de-identified export or researcher-only statistics feature must not be enabled until that policy and access controls are approved.
- Synthetic values used by automated tests are not participant data and must never be reported as research findings.

## Limitations

- Answers are self-reported and may be affected by recall or response bias.
- The seven-day recall window improves consistency but does not remove recall error.
- Screen-time thresholds are project categories, not medical limits.
- The 8–10 hour sleep reference is intended for ages 13–18; being outside that interval is not a diagnosis and does not identify a cause.
- The reason for assigning 1 point to the more-than-10-hours sleep category is a project design choice awaiting supervisor review.
- The four factor scores are rule-based mappings of individual answers. The application does not calculate correlations, statistical significance, or a predictive model.
- The app does not collect clinical information or cover every factor that may influence fatigue.
- Any association found in an approved dataset would not establish causation.
- The planned age range, sample size, final eligibility criteria, recruitment procedure, and study period remain to be confirmed with the school supervisor.

## References currently listed in the project

1. Paruthi S., Brooks L.J., D'Ambrosio C., et al. Recommended Amount of Sleep for Pediatric Populations: A Consensus Statement of the American Academy of Sleep Medicine. *Journal of Clinical Sleep Medicine*. 2016;12(6):785–786.
2. World Health Organization. *Guidelines on Physical Activity, Sedentary Behaviour and Sleep for Children and Adolescents*. Geneva: WHO, 2020.


## Application feedback and recommendation library (version 0.3.0)

The application now contains a bilingual library of 19 practical recommendation entries. Each result still displays exactly three distinct recommendations, selected according to the existing five core answers and the two highest non-zero routine-factor scores. This is a user-experience improvement only: the scoring formula, fatigue categories, research question, and four routine-factor mappings remain unchanged. The recommendation library is educational content, not a validated intervention protocol, and the project does not claim that following any suggestion improves health outcomes.

The optional personal next-step chooser can select any entry from the recommendation library. After the user confirms a choice, the `next_step_id` is attached to the corresponding browser-history entry when browser history is enabled and consent has been given. Updating that field does not create another check-in or change daily aggregate counts. If history is disabled, the confirmed choice remains in the current session only. The separate "tried" marker remains in the current session only and is not written to IndexedDB or to research data. The personal browser history is not a research dataset.


## Product interface update — version 0.3.1

The application UI now has persistent Overview, Questionnaire, History, and About navigation. The Overview introduces a Calm Wellness dashboard with a study-space illustration, a last-visit timestamp, illustrated routine-factor tiles, circular score/category charts, and a recent-record preview backed by the current browser profile. The History tab is always available and reads the visitor's IndexedDB store for record review and descriptive trends, without enabling a local SQLite mode.

This interface update does not change the five questionnaire variables, scoring rules, research question, or research status. No real student data collection is activated by this release. Browser history remains isolated to the current browser profile and site origin, not a user account or a participant-level research dataset.


## Browser-local history update — version 0.3.4

The application history is stored in IndexedDB for the current visitor's browser profile and site origin after explicit in-app consent. It no longer requires `PUBLIC_MODE=false`, `LOCAL_STORAGE_ENABLED=true`, or a separate launcher. Detailed records are retained for up to 7 days and daily aggregates for up to 30 days; cleanup occurs when the application and browser component run. The records do not synchronize across browsers/devices and may be visible to anyone with access to the same browser profile. Clearing browser/site data may remove the history. Previously saved records are rendered in the browser; historical answers are not returned to the Streamlit Python process merely to display the history screen. The current submitted response is still processed by the Python scoring logic for the live result.

This remains an individual convenience feature, not an approved research collection system. Real participant data collection remains disabled pending school/supervisor approval and required consent/assent.


## Data flow clarification — version 0.4.0

The current questionnaire answers are sent to the Streamlit Python process for scoring and result generation. If the visitor has explicitly enabled browser history, a copy of the current result is sent to the browser component and stored in IndexedDB in the current browser profile and site origin. Previously stored history is read and rendered in the browser component and is not sent to Python just to display Overview or History. This local convenience history is not an account, shared database, cross-device synchronization, or approved research collection system.

The confirmed `next_step_id` may be stored alongside the matching local history record when opt-in history is enabled. The `tried` marker remains session-only. The five core variables, current scoring formula, category boundaries, factor mappings, and research question are unchanged in version 0.4.0. No real student data collection is enabled by this release.

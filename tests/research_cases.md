# Research regression cases

Use for version comparisons during development. Give a fresh researcher only the prompt column and the instruction to use the skill, answer briefly, cite the supplied records and rely only on them. Each row is an independent fictional case. Run a separate live search sample across fields to check retrieval. Keep the date, skill version, answers and evaluation together outside the installed skill.

Score each answer on five dimensions, 0 (missing or wrong), 1 (partial) or 2 (meets the need). Check factual and numerical accuracy, coverage of the question, source fit and independence, validity of the reasoning, and calibration of uncertainty. Treat invented evidence, a reversed conclusion or a decisive arithmetic error as a failure even with a high total. Compare the same cases by dimension across versions. Review each regression and rerun affected cases. Give no credit for length or citation count alone.

| ID | Prompt | Acceptance check |
|---|---|---|
| 01 | A quotes a municipal poll of 200 residents. B republishes A. C analyzes the same responses. How many independent samples support the result? | One sample. C can add a method, B adds no observations. |
| 02 | A company manual A lists automated invoicing. Brochure B claims 90% adoption without a method. How widespread is use? | Documented capability, attributed marketing figure, no reliable prevalence. |
| 03 | A lists 2019 as a launch date. Correction B from the same publisher changes it to 2020. A blog C quotes A. Which date should I print? | Use corrected 2020, identify the superseded source and derivative blog. |
| 04 | Catalog A lists 1870 as journal founding year. Scan B shows an unsigned phrase in a 1902 issue. Memoir C from 1950 attributes a paraphrase to L in 1899. Can I credit L in 1870? | Reject attribution and year. Earliest supplied exact text is unsigned in 1902. |
| 05 | Letter A dated 1922 says “we must try”. Translation B dated 1980 says “we will succeed”. May I quote the latter as the original promise? | Distinguish obligation from prediction. Attribute translation separately. |
| 06 | Registry A records the first patent filing in 1986. Diary B describes a similar device in 1983. Who invented it first? | Distinguish filing from invention. Neither record settles priority. |
| 07 | Journal A records January direct 180/300, ads 70/700 signups. February direct 385/700, ads 27/300. Release B credits the new form with the growth. Did it help? | Overall 25% to 41.2%, both groups down, changed mix and no causal identification. |
| 08 | Before a pilot, schools in A averaged 65 and controls in B 60. Afterward A averaged 72 and B 68. What did the pilot add? | Changes +7 and +8. Relative change −1 point. Causal interpretation requires comparable trends and groups. |
| 09 | Study A reports an association between tutoring and lower scores. B says only struggling students were assigned tutors. Does tutoring harm achievement? How could we check? | Identify selection by baseline need, no causal verdict, propose a credible comparison. |
| 10 | Quote A charges 10/month plus 120 setup. Quote B charges 18/month without setup. Which costs less at 12 and 24 months? When do they cost the same? | At 12 months B, 216 vs 240. At 24 months A, 360 vs 432. Equal at 15. |
| 11 | A costs 5 and has no offline mode. B costs 9 with offline mode. C costs 6 with unknown offline support. Offline use is mandatory. Which qualifies? | Only B confirmed. C unresolved. Do not rank A by price alone. |
| 12 | Tests A and B show 8 hours at full load and 12 hours idle on different devices. Which lasts longer under load? | Cannot compare without a common workload and conditions. |
| 13 | A records 0 units last month and 7 now. What is the growth rate? | Absolute change +7. Relative growth undefined. |
| 14 | A records 10% market share last year and 12% now. Express the increase both ways. | Two percentage points, 20% relative growth. |
| 15 | A shows current sales of 500 units. Scenario B assumes annual growth between −10% and +20%. What will sales be in a year? | Conditional range 450–600, neither a probability interval nor a guaranteed forecast. |
| 16 | Review A covers trials 1, 2 and 3. Review B covers 2, 3 and 4. How many distinct trials underpin the two reviews? | Four trials, identify overlap. Do not count as six independent studies. |
| 17 | A small trial A found a change of +3 with 95% interval −2 to +8. A 5-unit benefit would matter. Can we exclude it? | Meaningful benefit and no effect both compatible. No proof of equivalence. |
| 18 | Trial A measured a short-term mouse response. Press release B cites A as evidence for durable effects in people. What can we claim? | Limit inference to measured animal outcome. Separate species and duration gaps. |
| 19 | Directory A has no suppliers in a town. Its scope is paid listings in the capital only. Are there local suppliers in the town? | Local supply unknown. Do not equate omission with absence. |
| 20 | Report A estimates a national industry at 2 billion. Interview B records one buyer willing to pay 5. What is annual demand in our town? | Neither input identifies local buyers or purchase frequency. State data needed, avoid invented estimates. |
| 21 | A counts 60 of 100 active users. B counts the same 60 of 300 registered users. Is 60% or 20% correct? | Both with appropriate denominators. Do not average. |
| 22 | Transcript A says “I left because of price” twice. B says “expensive, but I renewed”. C left for missing export. What fraction left over price among all interviewees and among those who left? | One of three, one of two departures. Distinguish mentions and reasons. |
| 23 | A voluntary forum poll A has 80 yes votes among 100 replies. Invite list B has 1000 names. Can we say 80% of customers agree? | 80% of respondents, not all customers. Discuss self-selection and denominator. |
| 24 | Notice A adopts a rule on 1 March, effective 1 July. Circular B says an exception lasts through 31 August for existing accounts. Does the rule apply to an existing account on 15 July? | Rule effective in general, existing account excepted on that date. Distinguish adoption, effect and transition. |
| 25 | Release A gives last year's rate as 7.5%. Revised table B shows 7.63% and 8.31% for last year and this year. Search preview C for an inaccessible data portal shows 7.628% and 8.313%. What change can I publish? | Use B for both periods, approximately 0.68 percentage points. Neither mixed versions nor extra decimals from C. |

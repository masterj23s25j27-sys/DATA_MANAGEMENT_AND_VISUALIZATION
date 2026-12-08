# Source acquisition plan

The priority list comes from slide 12 of the supplied speech. The workflow below records what actually shipped and what evidence a future pull needs.

| Priority source | Present in this release | Acquisition details for the next snapshot |
| --- | --- | --- |
| NHSBSA English Prescribing Dataset | Candidate | Preserve monthly publication version, practice or geography, BNF code, items and cost definitions. Add an explicit code and geography crosswalk. |
| IHME Global Burden of Disease or NCD-RisC | Candidate. A WDI diabetes indicator is already present as a separate benchmark. | Record country, year, age range, sex, outcome definition, whether the value is modelled and the uncertainty interval supplied by the provider. |
| OpenFDA FAERS quarterly files | Candidate | Preserve quarter and case-version identifiers, MedDRA terminology, drug names and deduplication method. Track reporting bias and any denominators supplied by other evidence. |
| WHO Global Health Observatory | HWF_0001 physician density snapshot supplied | Preserve indicator ID, exact OData query or export version, country code, observation year, dimensions, original rate denominator and coverage gaps. Review nursing and pharmacy indicators separately. |
| CPIC and PharmGKB | Candidate references | Record guideline or table version, population scope, licence and measurement definitions. |

Medicine-shortage candidates include OpenFDA, EMA and NHS Specialist Pharmacy Service. Prescribing candidates also include OpenPrescribing. Plan access and retain geographic and temporal scope before comparing those sources with the curated supply profiles. The provider catalog also covers controlled-access sources and public reference material.

For each new pull record the provider, endpoint and parameters, retrieval timestamp, publication date, licence, access constraints, covered geography and period, grain, units, candidate key, raw path, file hash, validation results and approval to use the source. Put the untouched snapshot beside its acquisition record. Give each normalized extract a derivation record so reviewers can trace the transformations back to the source file.

Evidence codes in the provider CSV refer to the supplied speech (A1), the copied Disease project catalog (P6), the sibling PharmaGuard source register (P8) and the copied external snapshot manifest (P10). [Evidence notes](acquisition_evidence.md) · [Endpoint notes](source_endpoints.txt)

# FairSeat Patent Draft Review: Issues to Fix Before Filing

**Purpose:** A candid technical and patent-drafting review of `FairSeat_Patent_Application_Form.docx`, compared with the FairSeat project materials in this repository.

**Scope and limitation:** This is a technical review and issue list, not a legal opinion or a patentability determination. The form says it collects information for drafting a patent application, so it may be an invention-disclosure intake form rather than a filing-ready complete specification. The review assumes India may be the intended jurisdiction because the form identifies Indian applicants/inventors and describes an Indian internship scheme. Confirm the intended countries and filing route with a registered patent agent or patent attorney. No comprehensive prior-art search has been completed.

## Executive assessment

The draft contains a useful description of a deterministic candidate-to-opportunity allocation prototype, but it is **not ready to file as a patent specification**. Its most serious weaknesses are:

1. It does not identify a convincing, claim-specific new contribution over established matching methods and ordinary software data structures.
2. If India is the filing jurisdiction, the draft faces a substantial computer-related invention issue under Section 3(k): calling software an “engine,” “system,” or “technical architecture” does not by itself establish patent eligibility.
3. It overstates what the current project implements and what its benchmarks prove.
4. Its independent claims combine many distinct software features, making the inventive core and claim scope difficult to understand.
5. It contains four embedded figures, but their arrows, labels, and reference numerals should be checked against the text and implementation.
6. Inventorship, applicant authority, ownership, disclosure history, and filing strategy need confirmation.

The strongest supportable technical description is narrower: FairSeat is a prototype that computes configurable fit scores, runs candidate-proposing deferred acceptance for multi-seat opportunities, uses a priority queue to manage each opportunity’s current holders, checks allocation invariants and blocking pairs under a declared preference/priority model, and exports a trace. The repository itself says the prototype does not establish official PM Internship Scheme rules, does not guarantee fairness or maximum total score, and uses synthetic/demo data. Do not describe those outcomes as verified production or scheme behavior.

## 1. Patentability and prior-art risks

### 1.1 India-specific Section 3(k) risk

The draft is centered on software, scoring, matching, data structures, and an advisory assistant. Section 3(k) of the Indian Patents Act addresses mathematical methods, business methods, algorithms, and computer programs *per se*. The 2025 Indian Guidelines for Examination of Computer Related Inventions say that examiners assess the substance of claims, not merely whether they are written as a system, method, device, or program. They discuss technical contribution/effect, but the draft must establish one through the actual claimed mechanism and disclosure; technical-sounding wording alone is not enough.

The present description mainly says the system allocates internships and improves matching throughput, auditability, and explanations. It does not yet establish why the claimed combination is more than implementing a known matching process on ordinary computing equipment. A patent professional should assess this against the current Indian Act, rules, CRI guidelines, and applicable decisions.

References:

- [The Patents Act, 1970 (IP India copy)](https://ipindia.gov.in/frontend/pdf/patents/1_113_1_The_Patents_Act__1970___incorporating_all_amendments_till_1-08-2024.pdf?v=20261103031145)
- [2025 Guidelines for Examination of Computer Related Inventions (IP India)](https://ipindia.gov.in/frontend/pdf/patents/guidelines/GUIDELINES%20FOR%20EXAMINATION%20OF%20COMPUTER%20RELATED%20INVENTIONS%20%28CRIs%29%20-%202025.pdf?v=20261028014300)

### 1.2 The prior-art section does not establish novelty or inventive step

The draft describes broad categories of alleged conventional systems—FCFS, greedy allocation, dense matrices, linear seat scans, opaque systems, and unsafe assistants—but names no specific patents, papers, products, publication dates, or technical sources. These are assertions about the field, not a prior-art comparison.

Deferred acceptance and many-to-one stable matching are established concepts. A preliminary scan also found patent disclosures concerning matching systems, including a document discussing Gale–Shapley matching and a patent on optimizing matches between mutually ranked groups. These are search leads only; they do not establish whether any particular FairSeat claim is anticipated.

Before making novelty claims, prepare a claim chart comparing each proposed independent claim with the closest patent and non-patent disclosures. Explain what each reference teaches, what the claim adds, and why that addition would not have been an obvious engineering choice. Do not assert that “traditional platforms lack” a feature unless the supporting search actually establishes that proposition.

References for search leads:

- [JP5011353B2, Matching system](https://patents.google.com/patent/JP5011353B2/en)
- [US20220230102A1, Techniques for increasing computing speed of optimized matches between groups with mutual ranked preferences](https://patents.google.com/patent/US20220230102A1/en)
- [Roth, Deferred Acceptance Algorithms: History, Theory, Practice, and Open Questions](https://www.nber.org/papers/w13225)

### 1.3 The inventive-step narrative is not a reasoned comparison

The draft lists four “technical advancements,” but mostly restates the design choices and benchmark results. It does not identify the closest prior art, define the difference, explain the technical problem arising from that difference, or show why a skilled person would not make the claimed change.

For example, a heap can make access to a weakest holder constant-time and removal/insertion logarithmic in capacity. That complexity follows from the heap data structure. The draft needs to identify a specific, non-obvious implementation contribution beyond applying an ordinary heap to an allocation algorithm. Likewise, sparse adjacency lists and integer-key hash maps are familiar software techniques; their inclusion is not, on its own, an inventive-step argument.

### 1.4 Stability is not the same thing as fairness

The draft repeatedly connects the system to “fairness,” grievances, transparent outcomes, and public allocation domains. Stability means there is no blocking candidate–opportunity pair **under the chosen preference lists, priorities, eligibility rules, and tie-breaks**. It does not itself establish equal treatment, distributive fairness, affirmative action, policy compliance, maximum total fit, or correct eligibility decisions.

The repository expressly limits its stability guarantee to its declared rankings and says the prototype does not guarantee fairness, maximum total score, or compliance with scheme rules. Use that same limitation in the patent draft. Do not imply that a stable matching is a fair or policy-compliant matching.

## 2. Technical statements that need correction or qualification

| Draft statement | What the current project supports | Required correction or evidence |
|---|---|---|
| Sparse graph storage avoids the full candidate × opportunity space. | The preference graph stores eligible acceptable edges. However, if a candidate has no submitted preference list, the engine scores and ranks every eligible company. In that mode the graph can approach the full Cartesian product and be dense. | State that the storage benefit depends on short, genuinely sparse submitted preference lists. Report density and end-to-end memory for sparse and dense inputs. |
| The cache removes redundant scoring during preference sorting, allocation, and stability audits. | The cache is populated by score-ranked preference construction and by proposed edges during allocation. `scoreFor()` returns a cached value if present, but otherwise recomputes the score without inserting it into the cache. | Describe precisely which score requests are cached and when fallback recomputation occurs. Avoid saying the cache eliminates all redundant work across all phases. |
| Sparse representation cuts overall memory substantially. | The benchmark compares simplified dense and sparse payload representations. It does not measure the entire program’s resident memory, including maps, vector capacities, score cache, temporary CSVs, trace, JSON export, and runtime overhead. | Label figures as payload-only measurements. Provide reproducible whole-process memory measurements before making a system-wide memory claim. |
| Heap seat management makes the overall allocator faster. | The company seat container is a `std::priority_queue` with a comparator that exposes the weakest current holder. Root inspection is O(1); pop/push operations are O(log k). | Keep claims scoped to those operations. Provide total runtime and workload comparisons if claiming end-to-end speedup. Identify what is inventive beyond an ordinary heap implementation. |
| The algorithm guarantees stable, candidate-optimal results. | Candidate-proposing deferred acceptance can produce the proposer-optimal stable result under the declared strict preferences/priorities and standard assumptions. FairSeat checks blocking pairs for its modeled preferences. | State all assumptions and model bounds. Do not imply candidate-optimality or stability relative to real-world preferences, unimplemented scheme rules, or inaccurate inputs. |
| The system guarantees fairness or avoids grievances. | The project has no live affirmative-action policy and says its cohort labels and data are synthetic. Stability and explanations are not fairness metrics. | Remove or materially qualify these claims. If a fairness claim is important, define the fairness criterion and validate it on suitable, authorized data. |
| The assistant cannot generate unsupported numbers or corrupt allocation state. | The assistant’s numeric guardrail checks whether numeric tokens appear in exported facts or retrieved passages. The assistant is architecturally advisory/read-only, but token presence does not prove the number is contextually correct or the whole answer is true. | Describe this as a limited numeric-token filter and a read-only boundary, not a guarantee against hallucination or factual error. |
| All claimed features are part of the matching invention. | The draft combines scoring/allocation with authentication, database versioning, simulation, retrieval, and chat guardrails. These components solve different problems and are not shown to be one inventive concept. | Identify the inventive core. Keep unrelated platform features only if they are necessary, supported, and properly linked to that core. |

### Benchmark caveats

The benchmark section should be reproducible and use comparable measures. In particular:

- The draft compares linear-scan holder-comparison counts with heap proposal counts and heap push/pop counts. Those are different operations; present comparable operation totals or explain the units carefully.
- The byte counts are for selected dense and sparse payload representations, not the full running service or actual peak memory use.
- Synthetic benchmark outcomes do not show real-world fairness, suitability for PMIS, or production scalability.
- Results such as aggregate fit improvements over a greedy baseline are specific to the generated data, seed, preference construction, and scoring rules. They are not a universal property of deferred acceptance.
- Include the exact command, source revision, compiler/options, workload parameters, seed, metric definitions, output, and measurement method for every result.

## 3. Claim-by-claim critique

### Claim 1 — System claim

This claim is overloaded. It combines a relational data store and access control, ingestion validation, policy scoring, cache, graph construction, proposal queue, heap seat manager, mathematical audit, and export. It is difficult to see which feature is the inventive center and why these parts form one inventive concept.

Specific issues:

- “Versioned candidate profiles,” “historical allocation runs,” and “optimistic concurrency control” are detailed platform features that may distract from the allocator and need clear support if retained.
- The 64-bit cache-key language is highly implementation-specific, while its asserted benefit is not measured as a distinct result.
- “Sparse” needs qualification because the project’s score-ranked mode may include all eligible company edges.
- The tie-break language should say explicitly that equal scores prioritize lower candidate IDs, so the weakest holder is the one with the larger ID.
- The verification engine needs to define its stability model and limits rather than claim an abstract “complete absence” without the preference and priority assumptions.
- The claim should be tested for unity, clarity, breadth, and fair support against the full description.

### Claims 2 and 7 — Heap complexity and graph storage

These claims state expected complexity for standard structures: inspect a heap root in O(1), remove/insert in O(log k), and store a graph in O(n + m + E). The draft needs to explain the non-obvious technical contribution, if any, beyond applying these known structures. The graph bound is also only a bound for graph storage; it does not describe total system memory or guarantee that E is small.

### Claim 3 — Stability verification

The claim should spell out the exact blocking-pair definition: the candidate prefers that acceptable opportunity to the final assignment (or is unmatched), and the opportunity has capacity or prefers the candidate to a current holder according to its defined priority. The check is only meaningful relative to those modeled rankings. Explain what is technically new about the verifier, rather than treating the property checked as a new algorithm.

### Claim 4 — Advisory assistant

“Communicatively coupled solely in read-only mode” and “numeric-claim verification” are broad phrases that need precise architectural and algorithmic boundaries. Numeric-token allowlisting is not semantic fact verification. The repository’s assistant is advisory and the project explicitly says retrieved sources improve traceability but do not guarantee correctness.

### Claim 5 — Preference simulator

The repository has a preference simulation endpoint that runs a preview against a version-checked snapshot. The draft should explain the technical contribution of this feature and whether it is central to the inventive concept. If it is a distinct feature, consider whether it belongs in a separate claim group or separate application after professional advice.

### Claims 6 and 7 — Method claims

The method claim mostly repeats the system claim in procedural form. System and method claim forms can both be used when supported, but repeating the same broad combination does not solve novelty, inventive-step, subject-matter, or scope problems. Ensure every step has clear support in the description and diagrams.

## 4. Disclosure, drawings, abstract, and form issues

### Drawings are present, but should be checked against the text

The document includes four embedded drawings for Figures 1–4. They are simple diagrams whose boxes primarily contain reference numerals, with the component descriptions supplied in the text. Keep the drawings, but check that every arrow, module number, caption, and claim reference agrees with the described data flow and implementation. Indian Rule 13 addresses drawings and their references.

### Title length and abstract format

The title, “System and Method for Deterministic Multi-Capacity Internship Allocation with Min-Heap Seat Management, Stability Verification, and Decoupled Audit Explanation,” is 18 words. Indian Rule 13 says a title would normally have no more than 15 words. The abstract should commence with the title; the current abstract starts with a summary sentence instead. The abstract appears under the 150-word maximum, but still needs the required opening/title treatment and a neutral, searchable summary.

### Enablement and best method

The document contains substantial implementation detail, but it should be checked against the source code and state the best method actually known to the applicant. Include enough detail for a competent reader to perform the claimed invention: input assumptions, data structures, comparator ordering, proposal/displacement behavior, score calculation, eligibility filtering, stability check, failure handling, and meaningful examples. Keep alternatives clearly marked as alternatives rather than implemented facts.

The Patents Act requires a complete specification to describe the invention and how it is performed, disclose the best method known to the applicant, and end with claims defining the requested protection. It also requires claims to be clear, succinct, fairly based on the disclosure, and directed to one invention or a linked inventive concept. [Section 10](https://ipindia.gov.in/frontend/pdf/patents/1_113_1_The_Patents_Act__1970___incorporating_all_amendments_till_1-08-2024.pdf?v=20261103031145#page=1). [Rule 13](https://www.ipindia.gov.in/acts/patent-rules-2003/rule-13).

### Drafting language and consistency

- Use “opportunity” or “company” consistently; the draft shifts terminology.
- Define “candidate,” “opportunity,” “priority,” “acceptable edge,” “stable,” “fit score,” “cutoff,” and “fairness” precisely.
- Replace promotional phrases such as “guarantee correctness,” “full algorithmic transparency,” and “strict guardrails” with verifiable behavior and stated limits.
- The section title “Best method of performance of the invention” should be changed to a standard, clear heading and should describe the best known method rather than repeat a sales overview.
- Check the description, claims, abstract, and figure labels for consistent reference numerals and terms.

## 5. Inventors, applicants, ownership, and disclosure history

The form lists multiple institutional applicants and several inventors. Before filing, establish:

- Which people contributed to the conception of the specific features that will actually be claimed. A person’s general project involvement, coding, supervision, or testing does not by itself answer inventorship; the contribution must be assessed against the final claims by a qualified professional.
- Whether every named applicant institution has authority and a legal basis to apply, and how rights were assigned or will be assigned by the inventors and any institution/employer under applicable agreements or policies.
- Whether the listed applicant entities, inventor names, departments, addresses, and required declarations are correct and authorized.
- Whether the code, poster, demo, presentation, Git repository, competition submission, or other materials have already been publicly disclosed, and on what dates. Give the patent professional the complete disclosure timeline before deciding filing strategy.

The form contains personal contact details and signature placeholders. This review intentionally does not reproduce those details. Confirm inventor data through a controlled copy and complete signatures/declarations only through the proper institutional process.

## 6. Practical order of work

1. **Confirm filing context:** intended country/countries, provisional versus complete filing, applicant authority, ownership, public-disclosure dates, and any institutional/competition rules.
2. **Choose the inventive core:** identify the single technical contribution in one clear sentence. Separate implemented behavior from proposed work and broad product aspirations.
3. **Do a focused prior-art search:** patent and non-patent literature for deferred acceptance, stable matching with capacities, heap-based seat management, sparse preference graphs, stability verification, and matching-platform patents. Build a claim chart before describing anything as novel.
4. **Reconcile every assertion with the repository:** verify algorithms, score rules, exact cache behavior, database/security features, assistant safeguards, and benchmark values. Correct or remove unsupported statements.
5. **Rework claims with a patent professional:** narrow the independent claim to the actual inventive contribution, define terms and assumptions, provide supported dependent claims, and assess unity and Section 3(k).
6. **Complete the specification:** add actual diagrams, reconcile reference numerals, correct the title/abstract, provide reproducible examples and best-mode details, and make the described alternatives technically clear.
7. **Review inventor/applicant and disclosure records:** document claim-level contributions, assignments/permissions, signatures, and all public disclosures.

## 7. Questions to put to the draft author

1. What is the single technical contribution you believe is new? State it in one sentence without using “AI,” “fair,” or “innovative.”
2. Which patent or publication is closest to that contribution, and exactly what does the proposed claim add?
3. What specific technical problem does the heap or sparse graph solve, and what full-system measurement demonstrates the effect?
4. Why would a skilled engineer not combine deferred acceptance, a standard heap, and an invariant check in the ordinary way?
5. Which claimed features are implemented now, which are planned, and which are only possible applications?
6. What evidence supports calling the allocation fair or suitable for PMIS, given the repository’s stated prototype limits?
7. Can another person reproduce every benchmark from checked-in source with the stated parameters and seed?
8. Where are Figures 1–4, which are referenced throughout the description?
9. What specific claimed contribution did each named inventor make, and what gives each applicant institution the right to apply?
10. Has any part of the invention already been disclosed publicly? Provide the exact dates, venues, URLs, and materials to the patent professional.

## Sources checked

- The supplied `FairSeat_Patent_Application_Form.docx`.
- Project overview and limitations in [`README.md`](README.md).
- Matching rules in [`docs/ALLOCATION_POLICY.md`](docs/ALLOCATION_POLICY.md) and [`docs/REQUIREMENTS_TRACEABILITY.md`](docs/REQUIREMENTS_TRACEABILITY.md).
- Allocation and scoring behavior in [`src/allocator.cpp`](src/allocator.cpp), [`src/scoring.cpp`](src/scoring.cpp), and [`include/company.h`](include/company.h).
- Benchmark methodology in [`benchmarks/allocator_benchmark.cpp`](benchmarks/allocator_benchmark.cpp).
- Official IP India Patents Act, Rules, and 2025 CRI guidelines linked above.

**Bottom line:** The draft has a credible prototype to describe, but its patent case is not yet demonstrated. Narrow the contribution, substantiate novelty and technical effect, correct the claims to match the implementation, and resolve the formal and ownership questions before filing.

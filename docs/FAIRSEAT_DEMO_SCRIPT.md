# FairSeat website demo script

**Suggested length:** 8–10 minutes  
**Demo URL:** [http://127.0.0.1:8000](http://127.0.0.1:8000)

## Before the demo

Make sure the local server is running and the candidate account has a **published allocation**. The replay and what-if simulator appear when a current result is available.

Seeded demo accounts:

- **Candidate:** `rahul.menon@sae.demo` / `DemoPass123!`
- **Allocator:** `admin@sae.demo` / `AdminPass123!`

Use the fictional demo profile. The assistant page may show an external-provider consent notice; if so, explain it and get consent before sending the demo question.

---

## 1. Opening and landing page — 45 seconds

**Action:** Open the landing page. Let the hero video play, then point out the navigation, headline, and calls to action.

**Say:**

> “FairSeat is a stable allocation platform. It brings candidate preferences and opportunity requirements together, then makes the resulting decisions easier to inspect.”

> “The landing page introduces the main idea: a candidate’s ranked choices meet opportunity capacity and priority rules. The rest of the site carries that same visual language into the candidate and allocator workspaces.”

Keep the opening short so you have time to demonstrate the actual workflow.

---

## 2. Candidate sign-in and profile — 1 minute

**Action:** Select **Sign in → Candidate portal**. Choose Rahul Menon’s demo profile, enter the demo password, and sign in.

**Say:**

> “I’ll start on the candidate side. A candidate can review their profile, see the opportunities in their preference list, and check whether an allocation result is available.”

Point out the profile fields and preference list. Avoid saving edits during the demo; saving profile or preferences changes the candidate data and can make the published allocation stale.

---

## 3. Allocation result and replay — 1½ minutes

**Action:** Select **Allocation Result** in the candidate sidebar. Show the outcome summary and the **Your allocation, step by step** timeline.

**Say:**

> “The result page gives the candidate the placement, preference rank, and fit score. The replay below is built from the allocation engine’s recorded events, so it shows the actual sequence for this run.”

For Rahul’s current seeded result, the replay shows a proposal to **Cognito Studio**, a provisional acceptance, a displacement after a higher-priority proposal, then a proposal and acceptance at **DataWave Studio**.

> “This makes the process easier to follow than a result label alone. The candidate can see that the first seat was provisional and why the process continued to another choice.”

Then point to **Allocation Fit & Choices** to show the choice-by-choice outcome and score breakdown.

---

## 4. What-if preference simulator — 1½ minutes

**Action:** In **Explore a different preference order**, drag an opportunity by its grip handle. For example, move DataWave Studio above Cognito Studio. Then select **Run what-if preview**.

**Say:**

> “This is a private scenario. I can reorder my choices and run the allocation engine again against the same cohort and rules.”

> “The preview compares this scenario with the official result and includes its own replay. It doesn’t save my preferences or change the published allocation.”

Point out whether the assignment changed. If it stayed the same, that’s still useful: the scenario can show how a different ranking affects the candidate’s result, including its preference rank, even when the assigned opportunity is unchanged.

**Important:** Don’t drag items in the regular **Opportunity Preferences** editor or select **Save preferences** during this part. Use only the scenario section so you don’t change the candidate’s saved preferences.

---

## 5. Candidate RAG assistant — 1 minute

**Action:** Select **AI Assistant** and ask:

> “Why was I matched to DataWave Studio instead of Cognito Studio?”

If the page asks for consent to use Groq, explain the notice before checking the consent box and sending the question.

**Say:**

> “The assistant helps the candidate understand their recorded outcome and supporting scheme information. The allocation itself is produced by the matching engine; the chat explains the result rather than assigning placements.”

Show the answer and any **Verified Sources** it returns. Keep the distinction clear: the assistant is advisory, and it does not change the allocation.

---

## 6. Allocator overview — 1 minute

**Action:** Sign out. Select **Sign in → Allocator workspace** and sign in with the seeded allocator account.

**Say:**

> “Now I’ll switch to the allocator view. This workspace gives the administrator a cohort-level view of candidates, opportunities, capacity, and published runs.”

Point out the overview charts, KPI cards, capacity and outcome chart, and previous allocation runs.

---

## 7. Candidate and opportunity management — 1 minute

**Action:** Open **Candidates**, then **Opportunities**. Show the records and the opportunity capacity or requirements fields.

**Say:**

> “Allocators can review candidate records and the opportunity requirements that the engine uses. This keeps the inputs behind the allocation visible to the people responsible for administering the program.”

For the demo, inspect the records without saving changes. Editing and saving inputs can invalidate the current result until the allocator runs a new allocation.

---

## 8. Allocation trace — 1 minute

**Action:** Open **Allocation Trace**. Step through events, then use **Next displacement** if available. Point out the proposal queue, company seat priority queues, and execution counters.

**Say:**

> “The trace exposes the mechanics of the matching run: proposals, competition for seats, acceptances, rejections, and displacements. The queue and seat-priority views help explain how the algorithm reached its final assignments.”

> “FairSeat’s engine uses candidate-proposing deferred acceptance. The trace lets us inspect how that process played out for this run.”

---

## 9. Policy scenarios and close — 1 minute

**Action:** Open **Policy Scenarios** and select **Generate Scenario Report**.

**Say:**

> “This report compares allocation outcomes across synthetic policy-weight scenarios. It’s useful for exploring how different weight settings may change cohort-level results; it’s descriptive and based on synthetic data.”

Close with:

> “FairSeat connects the candidate’s view of the process with the allocator’s view. Candidates can inspect their result and explore private preference scenarios, while allocators can review the inputs, allocation trace, and cohort-level outcomes.”

---

## Likely professor questions

**“What does stable mean here?”**

> “Under the preferences and priority rules used for the run, there isn’t a candidate–opportunity pair that would both prefer to be matched to each other over their current outcome.”

**“Does a stable result automatically mean the allocation is fair?”**

> “No. Stability is a property of the matching under the declared preferences and rules. It doesn’t, by itself, establish broader social fairness.”

**“Does the AI choose who gets placed?”**

> “No. The matching engine computes the allocation. The RAG assistant helps candidates understand recorded results and scheme information.”

**“Can the what-if preview change the official result?”**

> “No. It runs a private scenario and displays the comparison without saving preferences or publishing a new allocation.”

**“What happens if the allocator changes data?”**

> “A new run is needed to publish results based on the updated inputs. The candidate portal reports when the current result is no longer up to date.”

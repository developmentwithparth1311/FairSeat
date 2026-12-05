# FairSeat Project Demo — Full Presenter Guide

**Recommended duration:** 12–15 minutes  
**Demo URL:** http://127.0.0.1:8000  
**Demo flow:** Landing page → candidate portal → result replay and what-if simulator → RAG assistant → allocator workspace → allocation trace and policy scenarios → close

This guide is written as a presenter script. Text in quotation marks can be said aloud. Bracketed phrases such as `[company name shown on screen]` are prompts to use the live page’s actual values.

---

## Before the presentation

Do these checks before your professor arrives so the live demo starts on the public landing page and the candidate portal already has a result to explain.

1. Start the local server and open **http://127.0.0.1:8000**.
2. Sign in once as the allocator with `admin@sae.demo` / `AdminPass123!`.
3. If the dashboard says there is no current allocation, select **Run allocation** and wait for it to finish. This publishes a result for the candidate portal. If a current allocation is already published, leave it as is.
4. Sign out, then sign in as a candidate and confirm the profile and allocation result load. Use a candidate whose result is present. The seeded accounts are listed in `rag_service/README.md`; their demo password is `DemoPass123!`.
5. Sign out again and return to the landing page. Keep the candidate account you checked in mind for the presentation.
6. Do not edit and save profile/preferences/opportunity data during this walkthrough. Those changes can make the currently published result stale.
7. If the assistant is configured for Groq or Gemini, read the provider notice aloud and check the consent box before submitting the sample question. If the app uses the local mock provider, say that the demo is using the local mock.

**Important:** A fresh local database starts without a published allocation. If the candidate page says the result will be available after allocation is published, sign in as allocator and run an allocation before beginning the talk.

---

## 0. Opening and project framing — 30 seconds

**Action:** Start on the public landing page. Pause briefly so the hero animation and headline are visible.

**Say:**

> “Good morning. Our project is FairSeat, a stable allocation engine for matching candidates to limited-seat internship opportunities. The goal is to make the matching process preference-led and easier to inspect. I’ll show the public introduction first, then follow one candidate’s experience, and finish in the allocator workspace.”

**Transition:**

> “I’ll start with the problem FairSeat is designed to address.”

---

## 1. Landing page hero — 45 seconds

**Action:** Point out the hero headline, video background, short explanation, and the two actions: **Enter FairSeat** and **Explore the platform**. Mention the top navigation links: Platform, How it works, and Live preview.

**Say:**

> “The landing page introduces the main idea: candidates rank the opportunities they want, while each opportunity has its own requirements and a limited number of seats. FairSeat combines those inputs in a matching process and records how it reached the outcome.”

> “The visual animation is decorative. The allocation itself is computed by the engine behind the application.”

Avoid saying the system guarantees fairness. A stable matching is stable under the preferences and priority rules supplied to this prototype; stability alone does not prove broader social fairness.

---

## 2. Landing page feature overview — 1 minute

**Action:** Select **Explore the platform** or scroll to the Platform section. Briefly point through the feature cards:

- Candidate preferences and their order.
- Stable matching / seat competition.
- Fit explanations and reason codes.
- Allocator controls and capacity.
- Audit trace and cohort insight.
- Candidate portal and skill guidance.
- Data preparation and policy scenarios.

Do not read every card word for word. Use the page to frame what you will demonstrate in the workspace.

**Say:**

> “These cards summarize the two sides of the product. Candidates can maintain their profile and choices and understand their result. Allocators can manage opportunities, review cohort outcomes, and inspect the trace behind a run.”

> “The AI assistant is an explanation layer for candidate questions. It does not make or change the placement.”

---

## 3. How it works and public live preview — 1 minute

**Action:** Scroll to **How it works** and point through Set up → Rank → Match → Understand. Then scroll to **Live preview** and click the three preview tabs: Candidate, Preferences, Outcome. The preview is marked illustrative.

**Say:**

> “At a high level, the workflow is: load candidate and opportunity information, record each candidate’s ranked choices, run the matching algorithm with the available seat capacities, and expose the resulting explanation.”

> “This public preview is illustrative. The signed-in workspace shows the actual records and output for the current local demo run.”

**Transition:**

> “Now I’ll move from the illustrative preview to the real candidate portal.”

---

## 4. Sign-in and candidate portal — 45 seconds

**Action:** Select **Sign in** or **Enter FairSeat**, choose **Candidate portal**, select the candidate you verified during setup, enter the seeded demo password, and sign in.

**Say:**

> “FairSeat has separate candidate and allocator workspaces. I’m signing in as a candidate so I can show the individual view first.”

> “Candidate access is tied to the signed-in account. The server uses that account to resolve which candidate profile and result the portal can display.”

Do not read the demo password aloud in front of an audience unless it is necessary; the presentation copy can show it as a demo credential.

---

## 5. Candidate overview and profile — 1 minute

**Action:** Show the candidate welcome card, allocation status, and profile fields. Point to skills, sector, location, CGPA, qualifications, and interests. Then point out the ranked **Opportunity Preferences** list.

**Say:**

> “The candidate portal starts with the candidate’s own profile and current allocation status. The profile fields are inputs used by the next allocation run. The preference list captures the candidate’s order, from the most preferred opportunity to the least preferred.”

> “I’m only reviewing the sample data today. If I save profile or preference changes, the current published result becomes stale and the allocator needs to publish a new run.”

Do not edit or save anything here.

---

## 6. Allocation result and outcome explanation — 1 minute

**Action:** Select **Allocation Result** in the candidate navigation or scroll to the result details. Point out the displayed match status, assigned opportunity, preference rank, score, and any score/cutoff details available in the live record. Then point to **Allocation Fit & Choices** and the recommended skill gaps.

**Say:**

> “This section shows the published result for this candidate. It connects the final assignment to the preference rank and fit information recorded by the allocation system.”

> “Below that, the choice-by-choice explanation distinguishes outcomes such as `matched`, `lost_seat`, and `not_reached`. These labels have different meanings. In particular, a `not_reached` option is not the same as failing a cutoff; the algorithm stopped after assigning a higher-ranked choice.”

> “The skill-gap list is calculated from the candidate’s skills and the requirements of relevant opportunities. It gives a practical direction for profile development, but does not promise a future score or placement.”

Use values visible on the current screen. Do not memorize or state hard-coded company names, scores, or cutoffs from another run.

---

## 7. Official interactive allocation replay — 1 minute

**Action:** Show **Your allocation, step by step**. Read the first few events from the screen. Point out proposal, acceptance, rejection, or displacement events if they appear in this candidate’s trace.

**Say:**

> “This is a replay of the events recorded by the published allocation run. It helps explain that an assignment is the result of proposals and seat competition, rather than just a final label.”

> “If a candidate is displaced from a seat, the trace can show that event and the process can continue to the candidate’s next acceptable choice. This is useful for explaining a result without asking the AI to reconstruct the allocation from memory.”

If the current candidate has no displacement event, say:

> “This particular candidate’s trace does not contain a displacement, but the same replay view displays the events that occurred for this run.”

---

## 8. What-if preference simulator — 1½ minutes

**Action:** In **Explore a different preference order**, drag one opportunity by its grip handle. Move it only one or two positions so the original list is easy to restore. Select **Run what-if preview** and point to the comparison and scenario replay. Do not use the regular Opportunity Preferences editor.

**Say:**

> “The candidate can explore a different preference order in a private scenario. I’ll move `[opportunity name]` and run the preview.”

> “The service runs the allocation engine again against the same cohort and rules, then compares the scenario with the published result. This is a simulation: it does not save the candidate’s preferences or replace the published allocation.”

> “Even if the assigned company stays the same, the preference rank or replay can still help explain how the alternate order changes the path.”

Use the **PRIVATE SCENARIO** label as a visual cue. Avoid clicking **Save preferences** in the regular profile section.

---

## 9. Candidate RAG assistant — 1½ minutes

**Action:** Navigate to **AI Assistant**. Before sending a question, read the provider notice. If an external provider is active, check the displayed consent box. Ask:

> “Why was I matched to `[company shown in my result]`, and which skill from my gap list should I focus on first?”

Wait for the response, then point out its Markdown formatting, source citations such as `[KB-1]`, and the verified-source list.

**Say:**

> “This is the candidate-facing RAG assistant. The service resolves my signed-in candidate record, retrieves relevant knowledge-base passages, and gives the language model those passages together with the candidate facts needed to answer. The model is instructed to cite retrieved knowledge and avoid inventing allocation or scheme numbers.”

> “The assistant explains the recorded outcome and offers skill guidance. The C++ allocation engine remains responsible for the placement; the assistant cannot alter the score, seats, or assignment.”

If the provider is external, say:

> “The notice tells us that minimized result and skill facts, the question, and limited recent chat history may be sent to the configured provider. The app asks for consent before sending the first external-provider chat request in this session.”

If the provider is the local mock, say:

> “For this demo, the local mock provider is active, so the assistant response is generated locally without sending chat data to an external LLM.”

Do not claim every policy answer is verified. Explain that the assistant should say when it cannot find a suitable official source.

---

## 10. Switch to allocator workspace — 30 seconds

**Action:** Sign out from the candidate portal, select **Sign in**, choose **Allocator workspace**, and sign in as the demo allocator.

**Say:**

> “I’ve shown the individual candidate experience. I’ll now switch roles to the allocator, who manages the cohort and the opportunities used by the process.”

---

## 11. Allocator overview and analytics — 1 minute

**Action:** On **Allocation Control & Analytics**, point to allocation status, candidate fit/placement chart, capacity/outcome chart, KPI cards, and previous allocation runs. Toggle **By Sector**, **By Fit Score**, or **By Choice Rank** if the data makes the chart legible.

**Say:**

> “The overview gives the allocator a cohort-level summary: placements, unmatched candidates, seats, and fit distribution. The chart views let the same candidate outcomes be explored by sector, score, or choice rank.”

> “Previous runs are retained so the allocator can distinguish the current published result from earlier execution history.”

Read the current dashboard values if useful, but describe them as values for this local demo dataset.

---

## 12. Candidates and opportunities — 1 minute

**Action:** Open **Candidates** and show the profile/status table. Open **Opportunities** and show seats and requirements. Keep these pages read-only during the presentation.

**Say:**

> “The candidate registry shows the profiles, preference lists, and allocation status. The opportunity registry shows the seat capacity and requirements used in the run.”

> “These are the inputs the allocator can review. If an administrator changes requirements or capacity, the prior result should not be treated as the current result; a new allocation run is required.”

Do not click **Save opportunities** or modify candidate records during this demo.

---

## 13. Run and inspect the allocation — 1½ minutes

**Action:** If time allows, return to the allocator overview and select **Run allocation** once using the unchanged demo inputs. Wait for completion and point out the updated status and run history. Then open **Allocation Trace**. Step through a few events with the arrows or slider; use **Next displacement** if enabled. Point to the proposal queue, seat priority queues, and execution counters.

If you already ran allocation during pre-demo setup and prefer not to create another run, skip the button and explain that it is the control used to publish a run; inspect the current result and trace instead.

**Say:**

> “When the allocator runs the process, the service passes the saved profiles, preferences, opportunity requirements, and policy to the C++ engine. The engine calculates the match and returns the recorded result and trace. The service publishes that result for the candidate portal.”

> “This trace view exposes the algorithm’s state as it runs: which candidate is proposing, which seats are held, and when a candidate is rejected or displaced. It gives us a concrete way to discuss how a final assignment was reached.”

> “The data structures support that process: a queue chooses the next candidate to propose, and each company’s priority queue helps identify its weakest current seat holder when it is full.”

Do not select **Reset current allocation**. It clears the current published allocation.

---

## 14. Policy scenarios — 1 minute

**Action:** Open **Policy Scenarios** and select **Generate Scenario Report**. Let the comparison render; point to the scenario names and outcome columns.

**Say:**

> “This page compares allocation outcomes under different policy-weight scenarios using synthetic cohorts. It helps us explore how changing weights may affect placement rates, average scores, and assignments.”

> “These comparisons are descriptive experiments, not proof that a policy is fair. A fairness claim would need a carefully defined fairness objective and a much broader evaluation.”

---

## 15. Closing — 30 seconds

**Say:**

> “To summarize, FairSeat connects candidate preferences and opportunity capacity through a stable allocation engine. Candidates can inspect their own result, replay the recorded allocation events, explore a private preference scenario, and ask an advisory RAG assistant for an explanation. Allocators can review the cohort, manage opportunity inputs, publish runs, and inspect traces and scenario comparisons.”

> “The key boundary is that the matching engine makes the allocation decision. The AI assistant helps explain available evidence; it does not make the placement.”

> “Thank you. I’m happy to answer questions.”

---

## Likely questions and concise answers

### “What does stable mean in your project?”

> “It means there is no candidate–company pair that would both prefer to be matched to each other over their current outcome, under the preference lists, company priorities, and capacity rules used in this run.”

### “Does a stable allocation guarantee fairness?”

> “No. Stability is a property of the matching under the model’s declared preferences and priorities. It does not, by itself, establish broader social fairness.”

### “What does the AI do?”

> “It retrieves relevant knowledge-base passages and combines them with the authenticated candidate’s result and skill facts to explain the result. The allocation engine, not the AI, makes placements.”

### “What if the knowledge base has no answer?”

> “The assistant is instructed to say that it cannot verify the fact and direct the candidate to an official source. Retrieval quality and source coverage still matter, so RAG reduces unsupported answers but cannot eliminate all model errors.”

### “How do you prevent it from answering unrelated prompts?”

> “There is a scope check before the model call, and the system prompt also limits the assistant to allocation, scheme guidance, and candidate skill advice. The scope check uses simple lexical rules, so it can have false positives or miss cleverly phrased requests; it is a practical guardrail, not a perfect semantic security filter.”

### “Can the what-if simulator change the candidate’s actual preference order?”

> “No. The scenario uses a temporary order and reruns the engine for comparison. It does not save the preferences or publish the scenario result.”

### “Is the candidate information sent to an external AI?”

> “It depends on the configured provider. The local mock runs locally. When Gemini or Groq is configured, the notice says minimized result and skill facts, the question, and limited recent chat history may be sent, and the interface requests consent before the external chat request.”

### “Is this using real PM Internship Scheme eligibility policy?”

> “This is a local project prototype with sample data and a limited knowledge base. It is not a complete verified policy implementation. Current eligibility decisions must be checked against official scheme sources.”

---

## Presenter reminders

- Use the live result on screen; do not quote old hard-coded company names or scores.
- Do not claim that synthetic scenario results prove fairness.
- Do not edit candidate profiles, preferences, or company requirements during the demo.
- Do not click **Reset current allocation**.
- Do not send a chat question to an external provider until the provider notice and consent step have been handled.
- The public landing preview is illustrative; identify it as such.
- The current candidate portal does not show a saved-questions feature. Avoid describing saved questions as implemented unless that UI is added later.


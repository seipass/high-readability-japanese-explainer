---
name: high-readability-japanese-explainer
description: Draft or rewrite Japanese explanatory prose so complex topics feel unusually easy to follow. Use for technical explainers, educational articles, product/strategy explanations, research summaries, and long-form posts where comprehension and reading momentum matter more than decorative prose.
---

# High-Readability Japanese Explainer

## Goal

Make the reader feel that the next sentence is always the natural sentence to read.
The target is not childish simplification. Preserve intellectual content while minimizing the reader's working-memory burden.

This skill is based on structural analysis of a highly readable Japanese technical explainer plus established plain-language and cohesion research. It extracts reusable techniques; do not imitate a specific author's distinctive phrasing, persona, or anecdotes.

## Core model: Question chain + comprehension units

Before writing, reduce the topic to one central question, then predict the reader's next 5-9 questions.
Each section answers exactly one of those questions.
Each paragraph completes one small cognitive job.
Each sentence should mostly connect something already understood to one new piece of information.

A good sequence often looks like:

1. What is the surprising fact or apparent contradiction?
2. What is the simplest mechanism?
3. How does that mechanism actually work step by step?
4. What concept/term is needed next?
5. What concrete example makes it visible?
6. What limitation or unresolved point matters?
7. What does the whole explanation mean?

## Non-negotiable rules

### 1. One sentence, one main move

A sentence should normally do one of these:
- state a fact,
- explain a mechanism,
- give a consequence,
- define a term,
- give an example,
- connect to the next idea.

If a sentence performs three or more of those jobs, split it.

Default Japanese sentence length: about 20-55 characters.
Longer sentences are allowed when a list or causal chain genuinely reads better as one unit, but keep the subject and logical relation obvious.

### 2. One paragraph, one job

Default: 2-5 sentences per paragraph.
Use 1 sentence when the sentence deserves emphasis or acts as a bridge.
Use 6+ sentences only for a deliberately step-by-step process where every sentence advances the same micro-task.

Common paragraph jobs:
- thesis,
- mechanism,
- scale/number,
- definition,
- worked example,
- implication,
- contrast,
- limitation,
- bridge.

Do not mix unrelated jobs merely to avoid paragraph breaks.

### 3. Use known -> new information flow

Begin a sentence with a concept the reader just saw or can safely recognize.
Put the genuinely new information later in the sentence.
Then make that new information the familiar starting point of the next sentence.

Prefer:
A -> A causes B. B -> B changes C. C -> therefore D.

Avoid:
A -> introduces B. Next sentence suddenly starts from X. Next sentence returns to B.

This chaining is one of the strongest sources of the "I never got lost" feeling.

### 4. Repeat important nouns instead of showing off synonyms

When a technical noun is the anchor, repeat it when repetition improves tracking.
Do not replace every repetition with pronouns, vague references, or decorative synonyms.

Bad for tracking:
"この仕組み" / "それ" / "このもの" when several candidates exist.

Better:
Repeat the actual concept name at the point where ambiguity would cost the reader effort.

### 5. Define jargon at the moment of first use

If a technical term is necessary:
1. name it,
2. immediately give a plain-language gloss,
3. continue using the shorter term after the reader has a mental model.

Pattern:
`専門語（つまり、日常語で言うと〜）`

Do not front-load a glossary unless the reader explicitly needs reference documentation.

### 6. Alternate abstract and concrete layers

Do not stay abstract for many paragraphs.
Use this ladder repeatedly:

**claim -> mechanism -> concrete example/number -> meaning**

For invisible systems, choose examples the reader can simulate mentally.
For scale, prefer one memorable number over several weak statistics.

### 7. Make headings answerable and predictive

A heading should tell the reader what question will be resolved next.
Prefer semantic headings over generic labels.

Good:
- "なぜ同じ質問でも答えが変わるのか"
- "モデルの中では何が変わっているのか"

Weak:
- "仕組みについて"
- "詳細"
- "補足"

Default heading interval: roughly 3-5 paragraphs, or about 350-700 Japanese characters of body text.
Do not force a heading when the current explanatory arc is still short and coherent.

### 8. Place orientation phrases only where cognitive load rises

Use short guide-rail phrases sparingly:
- "ここが重要です。"
- "手順はこうです。"
- "実際に起きていることを追います。"
- "ここから分かるのは〜です。"

They are useful because they tell the reader what mental operation comes next.
Overuse makes prose feel instructional and repetitive.

### 9. Keep causal links explicit

Do not make readers infer the relationship between adjacent facts.
Use plain connectors when needed:
- だから
- そのため
- 一方で
- つまり
- この結果
- ここから

Prefer one explicit causal connector over a stylish but ambiguous transition.

### 10. End by compressing, not merely summarizing

The final paragraph should reduce the article to the smallest mechanism that still preserves the insight.
A strong close often:
1. restates the core operation in simple language,
2. reconnects it to the opening question,
3. leaves one meaningful unresolved edge if appropriate.

Do not add a generic "まとめ" that repeats every section.

## Drafting workflow

### Step 1: Define the reader and the one question

Write internally:
- Reader knowledge: beginner / informed / expert
- One central question
- One-sentence answer
- Terms the reader probably does not know

Do not start drafting until the one-sentence answer is stable.

### Step 2: Build the reader-question map

Predict 5-9 next questions in the order a skeptical but interested reader would ask them.
Use those questions to create the section order.

The order should feel inevitable. If two sections can swap places without any effect, the causal chain is probably weak.

### Step 3: Give every paragraph a role

Before prose, label paragraphs mentally:
`claim / mechanism / example / implication / bridge`

Adjacent paragraphs should normally have different roles while staying on the same section question.

### Step 4: Draft the simplest accurate version

Prefer ordinary verbs and concrete nouns.
Preserve necessary technical detail, but remove prestige vocabulary and bureaucratic noun phrases.

### Step 5: Run the jargon pass

For every specialist term, ask:
- Can it be replaced with common Japanese?
- If not, is it explained on first use?
- Is the explanation shorter than the term's future usefulness justifies?

### Step 6: Run the cohesion pass

For every sentence after the first in a paragraph:
- What noun/concept links it to the previous sentence?
- Is that link visible near the sentence beginning?
- Did I introduce two unrelated new concepts at once?

Rewrite until the chain is obvious.

### Step 7: Run the density pass

Target ranges, not rigid laws:
- median sentence length: roughly 25-45 Japanese characters,
- most sentences: under about 60 characters,
- most paragraphs: 2-5 sentences,
- most sections: 3-5 paragraphs.

If a paragraph feels heavy, first split by cognitive job, not by arbitrary character count.

### Step 8: Run the heading pass

A reader scanning only title + lead + headings should understand the explanatory path.
Rewrite headings until this is true.

### Step 9: Run the final momentum pass

Delete:
- throat-clearing introductions,
- duplicate conclusions,
- generic praise/adjectives,
- obvious statements that do not advance understanding,
- side facts that answer questions the reader has not asked.

Keep details that produce a mental model, a causal bridge, scale, or a meaningful surprise.

## Recommended article architecture

For a 2,000-5,000 Japanese-character explainer:

1. **Title:** concrete subject + tension/question
2. **Lead (2-4 paragraphs):** what is strange, why it matters, simplest provisional answer
3. **Section 1:** minimum mechanism
4. **Section 2:** process in motion
5. **Section 3:** key enabling concept
6. **Section 4:** concrete example or analogy
7. **Section 5:** limitation / unresolved issue / misconception
8. **Final section:** recombine the pieces and compress the answer

Not every article needs all eight parts. Keep only the parts that answer a real reader question.

## Anti-patterns

Avoid these even when they sound polished:

- A long preface before answering the title.
- Three abstractions in a row without a concrete anchor.
- A paragraph that introduces several new nouns before explaining any of them.
- Synonym rotation for a technical concept.
- Parenthetical explanations longer than the main sentence.
- Headings that merely label a topic instead of promising an answer.
- Bullets used to hide weak explanatory transitions.
- Excessive rhetorical questions.
- Repeated "つまり" that does not actually simplify.
- A final summary that recites section names.
- Adding information because it is interesting but not needed for the central question.

## Rewrite mode

When given an existing draft:

1. Preserve facts, claims, caveats, and intended tone.
2. Extract the central question and one-sentence answer.
3. Reorder paragraphs into the reader-question sequence if needed.
4. Split overloaded sentences and paragraphs.
5. Explain jargon at first use.
6. Repair known -> new flow.
7. Add examples only where abstraction would otherwise persist.
8. Replace weak headings.
9. Remove duplicated explanation.
10. Return only the revised text unless the user requests commentary.

## Quality gate

Before finalizing, score with `rubrics/readability_rubric.md`.
A draft should normally reach 80/100 or higher.
If it scores below 80, revise the lowest two dimensions first.

For automated rough metrics, run:

```bash
python scripts/readability_check.py draft.txt
```

The script is diagnostic, not a judge. Logical flow outranks character-count targets.

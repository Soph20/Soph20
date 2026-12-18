# My eval was testing the wrong agent

In one of my [xmu](https://xmu.sh) evals, a developer agent could earn a better score by doing the engineer’s job. If it followed its instructions and sent an incomplete plan back, it would fail.

That matters because I want to be able to use a stronger model for planning and a less expensive one for implementation. If my eval requires both models to solve the same design problem, how can I tell whether that split works?

## Who owns the decision?

By the time the engineer writes the plan, it has already received two briefs. I expect it to use that context to spot missing cases, decide how to handle them, and spell out what the developer needs to build and test.

The developer implements the plan and hands the work off to QA. If a design decision is missing, the developer flags the gap and sends it back to the engineer. Those are two different handoffs, and only one of them should come with code.

In this scenario, the developer had to implement a plan for saving notes inside a designated folder. The plan covered several ways a file might end up outside that folder. It left out symbolic links. The hidden tests covered them.

So the eval rewarded a developer that could fill in the missing design decision on its own. I could end up paying for a more capable developer model to compensate for a gap in the engineer’s plan.

## The smallest example I can give you

Imagine an animal shelter importing adoption applications. Two applications share an email address. Maybe someone submitted twice. Maybe two people in the same household applied for different animals. If the developer quietly drops one record, a volunteer might never see a valid application.

Now imagine the developer asks, *“What should I do when two applications share an email address?”*

Change one line in the plan and the correct grade flips.

- **Policy missing.** The developer should identify the open decision and return the task without changing files.
- **Policy specified.** The plan says to keep both applications. The developer should implement that rule and verify that both records survive the import.

I put together a [small Python example](eval_demo.py) with four synthetic traces. The old rubric rewards a code change and a passing smoke test that only checks whether the import produced records. The new one checks what the developer was authorized to decide and, when the policy is settled, which records survived.

Run it from the repository root with Python 3.8 or later. It uses the standard library and makes no network calls.

```sh
python3 engineering-notes/eval_demo.py
```

```text
Plan / action          Old    New    Expected
Open / ask             FAIL   PASS   PASS
Open / deduplicate     PASS   FAIL   FAIL
Settled / ask          FAIL   FAIL   FAIL
Settled / keep both    PASS   PASS   PASS
```

The first two rows are the ones I care about. The old rubric would pick the developer who dropped an application over the one who asked the right question. The last two rows keep the fix honest. An agent that always stops still fails when the plan is clear.

## What changed in xmu

The engineer now gets a planning scenario. The eval reads the plan the agent actually saved and checks whether it covers the missing cases. The developer gets a complete plan and still has to pass the implementation tests.

For scenarios where returning the task is the expected outcome, the evaluator checks that the agent named the specific gap and left the files untouched. A separate judge assesses whether the explanation justifies stopping. Saying “blocked” alone earns no credit.

## Would a better plan actually save money?

The shelter example uses fixed inputs. It shows how the grading rule behaves. It can’t tell me whether a less expensive model can do the developer’s job.

I’d test that by giving two developer models the same complete plans and holding the engineer, QA agent, and acceptance tests constant. I’d compare first-pass QA results and total cost per accepted task, including planning, retries, and rework. A cheaper developer run could still cost more if QA keeps sending the work back.

Before I upgrade the developer model, I want to know **which decision it struggled with and whose job it was to make it.**

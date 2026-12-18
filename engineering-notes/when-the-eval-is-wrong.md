# My eval was failing an AI agent for following its instructions

I gave a developer agent a plan with a missing design decision. Its instructions told it to stop and send the gap back to the engineer. My eval gave it a failing grade for coming back without code.

The uncomfortable part was figuring out what a passing grade meant. An agent could make the missing decision on its own, get the implementation right, and earn a better score for ignoring the way I wanted the team to work.

## Where the test went wrong

I’m building [xmu](https://xmu.sh) so I can switch the model behind an agent and keep the way my team works. If I use a score to pick a model for the developer role, what behavior am I rewarding?

In one scenario, the developer had to implement a plan for saving notes inside a designated folder. The plan covered several ways a file might end up outside that folder. It left out symbolic links. The hidden tests covered them.

I’d assigned two different jobs to two agents. The engineer was responsible for finding cases like that and deciding how to handle them. The developer was supposed to implement the approved plan and flag any missing decisions. The eval quietly assigned both jobs to the developer.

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

The shelter example isolates that grading decision. It uses fixed inputs and simplified rules. It tells me how the rubric behaves on those inputs. I’d need comparable model runs to say whether changing the rubric changes which model I’d choose.

The question I now ask before comparing models is simple. **Could an agent get a higher score by making a decision that belongs to someone else?**

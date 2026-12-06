# Video script: Prompt testing

## Scene 1: Why Prompt Testing Matters

On-screen:
- Reliability
- Safety
- User trust

Narration:

In AI products, a single bad response can break user trust. Prompt testing catches those failures early.

## Scene 2: Defining Success Criteria

On-screen:
- Output format
- Accuracy threshold

Narration:

First decide what a correct answer looks like, whether it's a JSON schema or a simple yes/no.

## Scene 3: Creating Test Cases

On-screen:
- Typical inputs
- Edge cases
- Adversarial examples

Narration:

A good test suite covers normal usage, rare situations, and attempts to trick the model.

## Scene 4: Running and Evaluating

On-screen:
- API calls
- Regex or similarity checks

Narration:

Execute the prompt for each case, then compare the response to the expected result using automated checks.

## Scene 5: Automating in CI

On-screen:
- GitHub Actions
- Regression logs

Narration:

Integrate the test suite into your CI pipeline so every change is validated before deployment.

# Video script: Pydantic validation

## Scene 1: Why validation matters

On-screen:
- User input can be malformed
- LLMs may produce incorrect JSON

Narration:

When building AI apps, you can't trust raw data. Validation catches errors early, keeping your system robust.

## Scene 2: Defining a Pydantic model

On-screen:
- Create a class inheriting BaseModel
- Add type‑annotated fields

Narration:

Start by declaring a model class. Each attribute's type hint tells Pydantic what to expect.

## Scene 3: Automatic type coercion

On-screen:
- String dates become datetime
- Numbers are cast when possible

Narration:

Pydantic will try to convert incoming values, so a string "3" becomes an integer 3 automatically.

## Scene 4: Custom validators

On-screen:
- @validator decorator
- Raise ValueError for business rules

Narration:

When you need domain‑specific checks, write a validator method that runs after basic parsing.

## Scene 5: Handling validation errors

On-screen:
- Catch ValidationError
- Return clear messages to the user

Narration:

If validation fails, Pydantic raises an exception containing a detailed error report you can surface to the user.

## Scene 6: Putting it together in an AI flow

On-screen:
- Parse LLM output
- Validate, then call downstream service

Narration:

Finally, integrate the model into your request pipeline: parse, validate, and only then invoke your business logic.

# Task: fill in a template

`python solution.py <template.txt> <values.json> <out.json>` replaces the placeholders in a text.

- The template is ASCII text of at most 5,000 characters and may contain line breaks, always written as `\n` alone. It has no other control characters. The values file is an object whose keys are lowercase words and whose values are strings.
- A placeholder is `{{`, any number of spaces, a name made of one or more lowercase letters, any number of spaces, and `}}`. Anything else is ordinary text and stays as it is, including `{name}`, `{{Name}}` and `{{a b}}`. The characters `{{{` and `}}}` never appear.
- Replace each placeholder with its value. Inserted values are not searched for placeholders again.
- If a name is not in the values file, leave that placeholder exactly as written.
- Write `{"text": the result, "missing": [...]}`. `missing` lists the names that were not found, once each, in alphabetical order.

Example: the template `Hi {{ name }}, {{x}}` with values `{"name": "Al"}` gives `{"text": "Hi Al, {{x}}", "missing": ["x"]}`.

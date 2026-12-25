# Task: apply a config patch

`python solution.py <base.json> <patch.json> <out.json>` reads two JSON files and writes the merged JSON.

- If the patch is not an object, the result is the patch itself.
- Otherwise start from the base, or from `{}` if the base is not an object, and go through the patch's keys.
- A `null` value removes the key if it is there. Any other value is merged into the key's current value by these same rules, so nested objects merge and everything else, lists included, is replaced.
- As a result, a `null` inside a patch object never appears in the output, even under a new key. A `null` inside a list stays.

Example: base `{"a": 1, "b": {"x": 1, "y": 2}}` with patch `{"a": null, "b": {"y": 3}}` gives `{"b": {"x": 1, "y": 3}}`. Key order and spacing do not matter.

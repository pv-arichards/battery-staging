# slugify

Turns text into a URL-friendly slug. One function, no dependencies.

- Lowercases the input.
- Splits each letter into a base letter plus accent marks, then removes every accent mark (U+0300 to U+036F), whether it came attached to a letter or on its own (for example, e with an acute accent becomes e). A letter that does not split, such as o with a stroke, is not folded: it counts as a non-alphanumeric character and becomes a dash.
- Replaces each run of characters outside a-z and 0-9 (after lowercasing) with a single dash, so the output holds only a-z, 0-9 and dashes.
- Trims leading and trailing dashes. Input made only of separators gives an empty string.
- Returns an empty string for an empty string.
- The input must be a string; any other type throws a TypeError.

Run the tests with `node slugify.test.js` (exit 0 on pass, 1 on fail).

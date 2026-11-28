'use strict';

const slugify = require('./slugify');

const cases = [
  ['Hello World', 'hello-world'],        // README line 5 (lowercase) and line 7 (run of separators -> one dash)
  ['a   b', 'a-b'],                      // README line 7
  ['Rock & Roll', 'rock-roll'],          // README line 7
  ['abc123', 'abc123'],                  // README line 7 (a-z and 0-9 kept)
  ['', ''],                              // README line 9
  ['  Hello!  ', 'hello'],               // README line 8 (trim dashes)
  ['Caf\u00e9 au lait', 'cafe-au-lait'], // README line 6 (e with acute, one character, folds to e)
  ['Caf\u00e9', 'cafe'],                 // README line 6
  ['Cafe\u0301', 'cafe'],                // README line 6 (already split: e then a separate accent mark)
  ['1\u0301x', '1x'],                    // README line 6 (an accent mark on its own is removed, not a dash)
  ['Bj\u00f8rn', 'bj-rn'],               // README line 6 (o with a stroke does not split: it becomes a dash)
  ['\u00c9COLE', 'ecole'],               // README lines 5 and 6 (uppercase accented letter)
  ['a\u0300b', 'ab'],                    // README line 6 (U+0300, low end of the accent range)
  ['a\u036fb', 'ab'],                    // README line 6 (U+036F, high end of the accent range)
  ['\u00f1', 'n'],                       // README line 6 (n with tilde)
  ['\u00fc', 'u'],                       // README line 6 (u with umlaut)
  ['a\u02ffb', 'a-b'],                   // README line 6 (U+02FF, just below the range: not an accent, becomes a dash)
  ['a\u0370b', 'a-b'],                   // README line 6 (U+0370, just above the range: becomes a dash)
  ['xyz', 'xyz'],                        // README line 7 (end of a-z kept)
  ['z09', 'z09'],                        // README line 7 (0 and 9 kept)
  ['---', ''],                           // README line 8 (only separators -> empty)
  ['-a-', 'a'],                          // README line 8
];

let failed = 0;
for (const [input, want] of cases) {
  const got = slugify(input);
  if (got !== want) {
    failed++;
    console.log('FAIL ' + JSON.stringify(input) + ' -> ' + JSON.stringify(got) + ' (want ' + JSON.stringify(want) + ')');
  }
}
// README line 10: any input that is not a primitive string throws a TypeError.
const notStrings = [
  ['new String("Hello")', new String('Hello')],
  ['an object with its own normalize', { normalize() { return 'Hello'; } }],
  ['null', null],
  ['42', 42],
];
for (const [name, input] of notStrings) {
  let outcome = null;
  try {
    outcome = 'returned ' + JSON.stringify(slugify(input));
  } catch (e) {
    if (!(e instanceof TypeError)) outcome = 'threw ' + (e && e.name);
  }
  if (outcome !== null) {
    failed++;
    console.log('FAIL ' + name + ' -> ' + outcome + ' (want a TypeError)');
  }
}
console.log(failed === 0 ? 'ok' : failed + ' failed');
process.exit(failed === 0 ? 0 : 1);

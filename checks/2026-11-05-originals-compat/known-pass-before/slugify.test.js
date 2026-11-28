'use strict';

const slugify = require('./slugify');

const cases = [
  ['Hello World', 'hello-world'],
  ['a   b', 'a-b'],
  ['Rock & Roll', 'rock-roll'],
  ['abc123', 'abc123'],
  ['', ''],
  ['  Hello!  ', 'hello'],
  ['Café au lait', 'cafe-au-lait'],
  ['Café', 'cafe'],
  ['---', ''],
  ['-a-', 'a'],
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

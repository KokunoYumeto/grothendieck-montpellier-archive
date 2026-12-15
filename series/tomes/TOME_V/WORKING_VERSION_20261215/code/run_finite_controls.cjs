const fs = require('fs');
const path = require('path');
const source = fs.readFileSync(path.join(__dirname, 'finite_controls.js'), 'utf8');
const actual = new Function(source)();
const expected = JSON.parse(fs.readFileSync(path.join(__dirname, 'finite_controls_output.json'), 'utf8'));
if (JSON.stringify(actual) !== JSON.stringify(expected)) throw new Error('Finite controls differ from recorded output');
process.stdout.write(JSON.stringify(actual, null, 2) + '\n');

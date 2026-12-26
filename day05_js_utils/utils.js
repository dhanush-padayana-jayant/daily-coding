// Day 5 - JavaScript: closures and higher-order functions.
// Run: node utils.js

function debounce(fn, ms) {
  let t;
  return (...args) => { clearTimeout(t); t = setTimeout(() => fn(...args), ms); };
}

function memoize(fn) {
  const cache = new Map();
  return (...args) => {
    const key = JSON.stringify(args);
    if (!cache.has(key)) cache.set(key, fn(...args));
    return cache.get(key);
  };
}

function groupBy(arr, keyFn) {
  return arr.reduce((acc, x) => { (acc[keyFn(x)] ||= []).push(x); return acc; }, {});
}

const assert = require("assert");

let calls = 0;
const slowSquare = memoize((n) => { calls++; return n * n; });
assert.strictEqual(slowSquare(9), 81);
assert.strictEqual(slowSquare(9), 81);
assert.strictEqual(calls, 1);

assert.deepStrictEqual(groupBy([1, 2, 3, 4, 5], (n) => (n % 2 ? "odd" : "even")),
                       { odd: [1, 3, 5], even: [2, 4] });

let fired = 0;
const d = debounce(() => fired++, 30);
d(); d(); d();
setTimeout(() => { assert.strictEqual(fired, 1); console.log("Day 5: all tests passed"); }, 100);

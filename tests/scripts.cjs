// Run with node tests/scripts.cjs from any working directory.
const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const { join } = require("node:path");
const { Script } = require("node:vm");
const html = readFileSync(join(__dirname, "..", "index.html"), "utf8");
let count = 0;
for (const match of html.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script>/gi)) {
    if (/\bsrc\s*=/.test(match[1])) continue;
    new Script(match[2], {
        filename: "index.html",
        lineOffset: html.slice(0, match.index).split("\n").length - 1
    });
    count++;
}
assert(count > 0, "Expected inline scripts");
console.log("Parsed", count, "inline scripts");

// Prints, as JSON, the top-3 card ids and the answer status the JavaScript engine gives
// for each question in the files passed as arguments. Used by tests/test_dashboard_parity.py.
const fs = require("fs");
const path = require("path");
const E = require("./engine.js");
const root = path.resolve(__dirname, "..");
const data = JSON.parse(fs.readFileSync(path.join(root, "data", "experiments.json"), "utf8"));
const cfg = JSON.parse(fs.readFileSync(path.join(root, "data", "search_config.json"), "utf8"));
const index = new E.Index(data.cards, cfg);
const out = {};
process.argv.slice(2).forEach(function (file) {
  JSON.parse(fs.readFileSync(file, "utf8")).questions.forEach(function (q) {
    out[q.q] = {
      top3: index.search(q.q, 3).map(function (h) { return h.card.id; }),
      status: E.ask(index, q.q).status
    };
  });
});
process.stdout.write(JSON.stringify(out));

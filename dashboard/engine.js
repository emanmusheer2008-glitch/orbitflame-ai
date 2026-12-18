/* OrbitFlame search engine in JavaScript.
 * A line-by-line port of src/orbitflame/{text,search,answer}.py so the dashboard
 * ranks cards the same way the Python code does. tests/test_dashboard_parity.py
 * checks that. Works in the browser (global OrbitEngine) and in Node (require). */
(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.OrbitEngine = factory();
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  function normalizeNames(text, names) {
    var re = new RegExp("\\b(" + names.join("|") + ")[\\s-]*(i{1,3}|iv|vi|v|[0-9]+j?)\\b", "g");
    return text.toLowerCase().replace(re, "$1-$2");
  }

  function endsWithAny(w, list) {
    return list.some(function (s) { return w.endsWith(s); });
  }

  function stem(word) {
    if (word.length <= 3 || word.indexOf("-") !== -1) return word;
    if (endsWithAny(word, ["ies", "ied"])) word = word.slice(0, -3) + "y";
    else if (word.endsWith("ing") && word.length > 5) word = word.slice(0, -3);
    else if (word.endsWith("ed") && word.length > 4) word = word.slice(0, -2);
    else if (endsWithAny(word, ["ses", "xes"])) word = word.slice(0, -2);
    else if (word.endsWith("s") && !endsWithAny(word, ["ss", "us", "is"])) word = word.slice(0, -1);
    if (word.endsWith("e") && word.length > 3) word = word.slice(0, -1);
    return word;
  }

  function words(text, cfg) {
    return normalizeNames(text, cfg.name_patterns).match(/[a-z0-9]+(?:-[a-z0-9]+)*/g) || [];
  }

  function tokens(text, cfg, dropStop) {
    var stop = dropStop === false ? new Set() : new Set(cfg.stopwords);
    var out = [];
    words(text, cfg).forEach(function (w) {
      if (stop.has(w)) return;
      out.push(stem(w));
      if (w.indexOf("-") !== -1) {
        w.split("-").forEach(function (p) { if (!stop.has(p)) out.push(stem(p)); });
      }
    });
    return out;
  }

  function cardCounts(card, cfg) {
    var w = cfg.field_weights;
    var parts = [
      [card.name + " " + card.full_name, w.name],
      [(card.aliases || []).join(" "), w.aliases],
      [(card.tags || []).join(" "), w.tags],
      [card.facility, w.facility],
      [card.summary, w.summary],
      [card.facts.map(function (f) { return f.text; }).join(" "), w.facts]
    ];
    var counts = new Map();
    parts.forEach(function (p) {
      tokens(p[0], cfg).forEach(function (t) { counts.set(t, (counts.get(t) || 0) + p[1]); });
    });
    return counts;
  }

  function namePhrases(card, cfg) {
    var names = [card.name, card.full_name].concat(card.aliases || []);
    var out = [];
    names.forEach(function (n) {
      if (n.length >= 3) out.push(" " + words(n, cfg).join(" ") + " ");
    });
    return out;
  }

  function Index(cards, cfg) {
    this.cfg = cfg;
    this.cards = cards;
    this.docs = cards.map(function (c) { return cardCounts(c, cfg); });
    this.lengths = this.docs.map(function (d) { var s = 0; d.forEach(function (v) { s += v; }); return s; });
    this.avgLen = this.lengths.reduce(function (a, b) { return a + b; }, 0) / this.lengths.length;
    this.phrases = cards.map(function (c) { return namePhrases(c, cfg); });
    var n = this.docs.length, df = new Map();
    this.docs.forEach(function (d) { d.forEach(function (_, t) { df.set(t, (df.get(t) || 0) + 1); }); });
    this.idf = new Map();
    this.maxIdf = 0;
    var self = this;
    df.forEach(function (c, t) {
      var v = Math.log(1 + (n - c + 0.5) / (c + 0.5));
      self.idf.set(t, v);
      if (v > self.maxIdf) self.maxIdf = v;
    });
  }

  Index.prototype.queryTokens = function (query) {
    var cfg = this.cfg, base = tokens(query, cfg), extra = [];
    base.forEach(function (t) {
      extra = extra.concat(tokens((cfg.synonyms[t] || []).join(" "), cfg));
    });
    return { base: base, extra: extra };
  };

  Index.prototype.search = function (query, k) {
    k = k || 5;
    var q = this.queryTokens(query), terms = q.base.concat(q.extra);
    var k1 = this.cfg.bm25.k1, b = this.cfg.bm25.b;
    var padded = " " + words(query, this.cfg).join(" ") + " ";
    var hits = [];
    for (var i = 0; i < this.docs.length; i++) {
      var score = 0, doc = this.docs[i];
      if (this.phrases[i].some(function (p) { return padded.indexOf(p) !== -1; })) score += this.cfg.name_boost;
      for (var j = 0; j < terms.length; j++) {
        var tf = doc.get(terms[j]) || 0;
        if (tf) {
          var norm = tf * (k1 + 1) / (tf + k1 * (1 - b + b * this.lengths[i] / this.avgLen));
          score += this.idf.get(terms[j]) * norm;
        }
      }
      if (score > 0) {
        var matched = Array.from(new Set(q.base.filter(function (t) { return doc.has(t); }))).sort();
        hits.push({ card: this.cards[i], index: i, score: score, matched: matched });
      }
    }
    hits.sort(function (a, b2) { return b2.score - a.score || (a.card.id < b2.card.id ? -1 : 1); });
    return hits.slice(0, k);
  };

  Index.prototype.matchedRatio = function (query, i) {
    var base = this.queryTokens(query).base;
    if (!base.length) return 0;
    var cfg = this.cfg, doc = this.docs[i], total = 0, found = 0, self = this;
    Array.from(new Set(base)).forEach(function (t) {
      var weight = self.idf.has(t) ? self.idf.get(t) : self.maxIdf;
      total += weight;
      var alts = [t].concat(tokens((cfg.synonyms[t] || []).join(" "), cfg));
      if (alts.some(function (a) { return doc.has(a); })) found += weight;
    });
    return found / total;
  };

  function detectFields(query, cfg) {
    var ws = new Set(words(query, cfg));
    return Object.keys(cfg.intents).filter(function (f) {
      return cfg.intents[f].some(function (w) { return ws.has(w); });
    });
  }

  function factsFor(card, field) {
    return card.facts.filter(function (f) { return f.field === field; });
  }

  function ask(index, query) {
    var cfg = index.cfg, hits = index.search(query, 4);
    if (!hits.length) return { status: "declined", related: [], facts: [], missing: [], message: "No curated card matches this question." };
    var top = hits[0], ratio = index.matchedRatio(query, top.index);
    var others = hits.slice(1, 3).map(function (h) { return h.card; });
    if (ratio < cfg.abstain.min_matched_ratio) {
      return { status: "declined", related: [top.card].concat(others), facts: [], missing: [],
        message: "No card covers enough of this question to answer from its sources. The closest cards are listed, but they are not an answer." };
    }
    var wanted = detectFields(query, cfg), facts, missing = [];
    if (wanted.length) {
      facts = [];
      wanted.forEach(function (n) { facts = facts.concat(factsFor(top.card, n)); });
      missing = wanted.filter(function (n) { return !factsFor(top.card, n).length; });
      if (!facts.length) {
        return { status: "field_missing", card: top.card, facts: [], missing: missing, related: others,
          message: top.card.name + ": the sources read do not state its " + missing.join(", ") + "." };
      }
    } else {
      facts = top.card.facts.filter(function (f) { return f.field === "purpose" || f.field === "findings"; }).slice(0, 3);
      if (!facts.length) facts = top.card.facts.slice(0, 3);
    }
    return { status: "answered", card: top.card, facts: facts, missing: missing, related: others,
      message: "From the card for " + top.card.name + "." };
  }

  return { Index: Index, ask: ask, tokens: tokens, stem: stem, words: words, detectFields: detectFields };
});

// The same ranking as rank() in catalog.py, so the page can re-score any set of answers.
// tests/test_tracker.py checks the two agree on every category.
// A pick is [product index, role, position, primary, alternative, mention].

export function rank(wave, scoring, keep = () => true) {
  const answers = wave.answers.filter(keep);
  const valid = answers.filter((a) => a.valid);
  const total = new Map();
  for (const a of valid) {
    for (const [i, role, position, primary, alternative, mention] of a.picks) {
      let t = total.get(i);
      if (!t) total.set(i, (t = { points: 0, primary: 0, alternative: 0, mention: 0, against: 0, mixed: 0 }));
      const bonus = scoring.bonus_roles.includes(role) && position ? 2.5 * Math.max(0, 6 - position) : 0;
      t.points += scoring.points[role] + bonus;
      t.primary += primary;
      t.alternative += alternative;
      t.mention += mention;
      t.against += role === 'negative' || role === 'strong_negative' ? 1 : 0;
      t.mixed += role === 'mixed' ? 1 : 0;
    }
  }
  const rows = [...total].map(([i, t]) => ({
    ...wave.products[i], ...t, score: (100 * t.points) / scoring.full / valid.length,
  }));
  rows.sort((a, b) => b.score - a.score || b.primary - a.primary || (a.name.toLowerCase() < b.name.toLowerCase() ? -1 : 1));
  return { rows, valid: valid.length, planned: answers.length };
}

// On the leaderboard: chosen, offered as an alternative, or objected to at least once.
export const ranked = (r) => Boolean(r.primary || r.alternative || r.against || r.mixed);

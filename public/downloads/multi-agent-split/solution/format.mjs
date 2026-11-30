export function format(counts) {
  return Object.entries(counts).sort(([a], [b]) => a < b ? -1 : a > b ? 1 : 0)
    .map(([tag, count]) => `${tag}: ${count}`).join('\n');
}

export function format(counts) {
  return Object.entries(counts).map(([tag, count]) => `${tag}: ${count}`).join('\n');
}

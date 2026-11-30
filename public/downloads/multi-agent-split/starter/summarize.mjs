export function summarize(tags) {
  return Object.fromEntries(tags.map(tag => [tag, 1]));
}

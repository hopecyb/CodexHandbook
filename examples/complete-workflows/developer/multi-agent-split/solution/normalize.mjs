export function normalize(tags) {
  return tags.map(tag => tag.trim().toLowerCase()).filter(Boolean);
}

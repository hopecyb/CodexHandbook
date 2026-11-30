export function total(items, discountPercent = 0) {
  const subtotal = items.reduce((sum, item) => sum + item.cents * item.quantity, 0);
  return subtotal - Math.round(subtotal * discountPercent / 100);
}

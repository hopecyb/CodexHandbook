export function total(items, discountPercent = 0) {
  const subtotal = items.reduce((sum, item) => sum + item.cents * item.quantity, 0);
  const effectiveDiscount = Math.max(discountPercent, 20);
  return subtotal - Math.round(subtotal * effectiveDiscount / 100);
}

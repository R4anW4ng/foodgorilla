## User Story
As a user, I want to place an order and checkout my selected meals so that my purchases are recorded and my daily macro intake is updated.

**Story Points:** 5
**Assigned:** Member 2

## Conditions of Satisfaction (CoS)
Given I have at least one meal in my active cart, when I confirm the checkout, then the system should convert my cart into a recorded order, display an order confirmation with the purchase summary, and automatically update my daily macro log with the order's total nutritional values.

## Acceptance Criteria
- [ ] User can open a checkout page that displays all cart items with quantities, customizations, total price, and total macros (Calories, Protein, Carbs, Fats).
- [ ] User can confirm the purchase via a "Place Order" action.
- [ ] On successful checkout, an order record is created (order ID, user ID, timestamp, line items, price total, macro totals).
- [ ] Order totals (price and macros) are recalculated and validated server-side against the cart contents before the order is saved.
- [ ] Successful checkout clears the active cart (hand-off to Story 10).
- [ ] Successful checkout writes the order's macro totals into the user's Daily_Logs entry for the current date (hand-off to Story 11).
- [ ] User is shown an order confirmation/receipt screen summarizing the purchase.
- [ ] A failed checkout (e.g., item became unavailable) shows a clear error message and preserves the cart unchanged.

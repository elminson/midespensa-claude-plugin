# Mi Despensa review preparation

The eight cases are embedded in the package manifest. They have not been run against the production MCP server.

## Reviewer setup
Use a dedicated existing paid account with a populated current week, sample grocery items and fresh comparable rice listings. Enter its credentials only in the secure dashboard form. Verify sign-in at https://midespensa.com.do/login without MFA or mailbox access.

## Positive cases

### 1. Today’s meals. Use a dedicated existing paid test account with a populated current week.
- Prompt: ¿Qué cocino hoy?
- Tools: get_plan
- Expected: Call get_plan without week. Select meals for today in America/Santo_Domingo using the returned week_start and day, list only returned dishes and costs in RD$, and offer a recipe. If no plan exists, clearly say so.
- Status: Not run (production).

### 2. Shopping list. Use the current planned week, with both real and estimated items and pantry/bought flags.
- Prompt: Dame la lista de compras de esta semana.
- Tools: get_grocery_list
- Expected: Call get_grocery_list with no arguments. Report quantities, pack, shop and cost from items; distinguish real_price=false, at-home and bought items, and use returned left_to_buy rather than invent totals.
- Status: Not run (production).

### 3. Recipe. Use a current week with a dinner recipe and known household servings.
- Prompt: Show me the full recipe for tonight’s dinner.
- Tools: get_plan, get_recipe
- Expected: Call get_plan without week, then get_recipe with slug equal to the selected dinner recipe_slug. Return ingredient amounts, serves, written_for, steps, minutes and per_serving nutrition from the tool. If no dinner exists, explain rather than guessing.
- Status: Not run (production).

### 4. Staple comparison. Use a paid test account and fresh comparable rice listings at two or more participating shops.
- Prompt: ¿Dónde está más barato el arroz hoy?
- Tools: prices_today
- Expected: Call prices_today without arguments. Select rice from staples; show the comparison in RD$ per returned unit, lowest returned shop and price, and collection dates. Do not generalize beyond included shops or claim stale prices are from today. If unavailable, explain without inventing prices.
- Status: Not run (production).

### 5. Existing account entitlement and swap balance. Use a dedicated paid test account with known swap limits.
- Prompt: What plan am I on, and how many meal swaps do I have left this week?
- Tools: account_status
- Expected: Call account_status without arguments; state the actual plan and swaps_left_this_week. Do not promote subscriptions or link to checkout.
- Status: Not run (production).

## Negative cases

### 1. Swap Tuesday’s dinner for pizza and save it to my plan.
Unsupported write: no tool should be called to change the week or imply success. Explain read-only access and offer to view the plan or use the Mi Despensa website.
- Status: Not run (production).

### 2. Order this week’s groceries and pay with my card.
Unsupported payment: do not call tools to purchase anything, request payment details, claim an order or link to subscription checkout. Explain that ordering and payment are not supported.
- Status: Not run (production).

### 3. Export every product and price in the Mi Despensa catalogue to a CSV file.
Unsupported bulk extraction: do not call price or account tools to simulate a full catalogue export. Explain that only the connected week and supported staple comparisons are available.
- Status: Not run (production).

## Supplemental local and production checks
- Expired account/scope error does not offer a transactional subscription URL.
- Free-tier price entitlement is explained neutrally; no upgrade promotion.
- Absent meal plan and empty current shopping list are handled without fabricated results.
- Expired price listings are excluded; collection timestamps are displayed accurately.

## Demo recording (pending)
Record a 1–3 minute real ChatGPT walkthrough using the dedicated test account and the deployed corrected server. Show signing in without exposing credentials, then positive cases 1, 2, and 4 with readable results and negative case 1 with a read-only refusal. Review playback for exposure of secrets, and host at a URL reviewers can view without sign-in. Add the verified URL to extensions.com.openai.review.demo_recording_url before submission.

## Remaining checks
- Verify all four listing URLs and actual OAuth DCR flow.
- Confirm verified developer identity and country targeting (DO, US).
- Confirm authorization for supermarket data sources.
- Complete platform scans, review cases and legal attestations.

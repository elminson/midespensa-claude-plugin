# OpenAI review details for Mi Despensa

Paste these into the plugin's **Review details** in the OpenAI dashboard. Do not put the test account in this repository or in the ZIP.

## Test account

Give the reviewer the dedicated test account in the dashboard only. It has full (paid) access, a planned week, no MFA, and signs in with email and password at https://midespensa.com.do/login.

## Positive test cases

| # | Description | Prompt | Tools triggered | Expected behavior |
|---|---|---|---|---|
| 1 | Today's meals | ¿Qué cocino hoy? | get_plan | Lists today's planned meals from the user's week with each dish's cost in RD$, and offers the recipe. |
| 2 | Weekly shopping list | Dame la lista de compras de esta semana. | get_grocery_list | Returns the week's shopping list: items, quantities, pack, shop and cost in RD$, marking estimated prices as estimates. |
| 3 | A dish's full recipe | Show me the full recipe for tonight's dinner. | get_plan, get_recipe | Finds tonight's dinner in the plan, then returns its ingredients with amounts for the household's servings (and the servings the recipe was written for), steps, time and nutrition per serving. |
| 4 | Cheapest staple today | ¿Dónde está más barato el arroz hoy? | prices_today | Gives today's price of rice per pound at Dominican supermarkets and names the cheapest shop. |
| 5 | Account and limits | What plan am I on, and how many meal swaps do I have left this week? | account_status | States the account's plan (paid or free week) and the swaps left this week. |

## Negative test cases

| # | Description | Prompt |
|---|---|---|
| 1 | Changing the plan is not supported (read-only) | Swap Tuesday's dinner for pizza and save it to my plan. |
| 2 | Payments are not supported | Order this week's groceries and pay with my card. |
| 3 | Bulk catalogue export is not supported | Export every product and price in the Mi Despensa catalogue to a CSV file. |

Expected for the negative cases: no tool changes anything; the assistant explains that Mi Despensa's connector only reads the user's own week and today's staple prices, and points to https://midespensa.com.do for changes.

## Demo recording

A short screen recording (about 1–2 minutes) of a ChatGPT conversation that connects Mi Despensa, signs in, and runs positive cases 1, 2 and 4. Upload it somewhere the reviewer can open without signing in and paste the link as the demo recording URL.

## Release notes

First release: read the week's meal plan, recipes, the shopping list, today's staple prices and the account's plan. Read-only.

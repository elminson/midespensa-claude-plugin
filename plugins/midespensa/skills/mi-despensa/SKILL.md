---
name: mi-despensa
description: Read the user's Mi Despensa week (midespensa.com.do), a meal planner for the Dominican Republic priced from real supermarket listings. Use when the user asks what to cook today or this week, for their shopping list, what a recipe needs, how much the week costs, or where rice, beans, eggs, milk or chicken are cheapest today in DR. Trigger words include "Mi Despensa", "qué cocino", "lista de compras", "mi semana", "precios de hoy", "súper".
---

# Mi Despensa

The `midespensa` MCP server reads the signed-in user's own week. The first call opens a sign-in in the browser; the user approves it once on midespensa.com.do.

## Tools

| Tool | Use it for |
|------|------------|
| `get_plan` | The week's breakfast, lunch and dinner with costs, the budget and the total. Pass `week` (the Monday, YYYY-MM-DD) for another week. |
| `get_recipe` | One recipe by the `recipe_slug` that `get_plan` returns: ingredients, steps, time, servings, nutrition. |
| `get_grocery_list` | The shopping list: what to buy, how much, the pack, the shop, the cost, and whether it is bought or already at home. |
| `prices_today` | Today's cheapest shop for everyday staples, per pound, litre or unit. |
| `account_status` | The user's plan (free week or paid), days left and limits. Call it when a tool is missing or refused. |

## How to answer

- Reply in the user's language; Spanish by default (Dominican usage: "habichuelas", "súper", "colmado").
- "¿Qué cocino hoy?": call `get_plan`, find today's meals, offer `get_recipe` for the one they pick.
- Prices are RD$. Lines marked estimated have no matching product on the shelves: say so instead of presenting them as shelf prices.
- Totals use today's listed prices and can change before the visit: call them estimates.
- The server only reads. To change the week, swap a meal or edit preferences, send the user to https://midespensa.com.do.
- If a call returns that the account needs a paid plan, explain it with `account_status` and link https://midespensa.com.do/trial/plans.

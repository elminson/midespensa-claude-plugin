# Mi Despensa

Brings your [Mi Despensa](https://midespensa.com.do) week into Claude: your breakfast, lunch and dinner plan, the shopping list priced from real Dominican supermarket listings, full recipes, and today's cheapest shop for everyday staples like rice, beans, eggs, milk and chicken.

Mi Despensa is a weekly meal planner for the Dominican Republic. You need a Mi Despensa account: the free week includes part of the tools and a paid plan includes all of them.

## Install

In claude.ai or Claude Desktop, add it from the plugin directory. In Claude Code:

```
/plugin install midespensa --marketplace elminson/midespensa-claude-plugin
```

## What you can ask

- "¿Qué cocino hoy?" / "What should I cook today?"
- "Dame la lista de compras de esta semana." / "Give me this week's shopping list."
- "¿Qué necesito para el moro de habichuelas?" / "What do I need for the rice and beans?"
- "¿Dónde está más barato el arroz hoy?" / "Where is rice cheapest today?"

## What it contains

- A skill, `mi-despensa`, that tells Claude when and how to use the tools and to answer in Spanish by default.
- A connection to the Mi Despensa MCP server at `https://midespensa.com.do/mcp`, with five read-only tools: `get_plan`, `get_recipe`, `get_grocery_list`, `prices_today` and `account_status`.

## What it sends and where

- The plugin talks only to `https://midespensa.com.do`. It runs no local programs, scripts or hooks and installs no packages.
- The first time a tool is used, your browser opens midespensa.com.do so you can sign in and approve access. Claude receives a token for your account only; it never sees your password.
- Each request reads your own plan, recipes or shopping list, or the public staple prices. The server only reads: it cannot change your week, your preferences or your billing.
- Calls are logged on Mi Despensa's servers for security and fair use, as described in the [privacy policy](https://midespensa.com.do/privacy).
- Disconnect at any time in Mi Despensa under **Ajustes → Apps conectadas**.

## Support

- Website: https://midespensa.com.do
- Email: hola@midespensa.com.do
- Privacy policy: https://midespensa.com.do/privacy
- Terms: https://midespensa.com.do/terms

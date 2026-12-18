# TTC demo marketplace

A Claude plugin marketplace from Toss the Coin, built for the AI & Popsicle training session. It holds one plugin, **ttc-linkedin**, which plans TTC's monthly LinkedIn calendar. All data it was demoed with is sample data.

## What's inside

```
.claude-plugin/marketplace.json        the marketplace (name: ttc-demo)
plugins/ttc-linkedin/
  .claude-plugin/plugin.json           the plugin (name: ttc-linkedin, v1.0.0)
  .mcp.json                            connectors: Canva (https://mcp.canva.com/mcp)
  skills/ttc-linkedin-calendar/        the skill: SKILL.md, references/, scripts/
```

## Install

**Claude Code**

```
/plugin marketplace add swethasreettc/ttc-claude-plugins
/plugin install ttc-linkedin@ttc-demo
```

Then ask "Plan TTC's January LinkedIn calendar", or run `/ttc-linkedin:ttc-linkedin-calendar`. The first Canva call asks you to sign in to Canva.

**Claude app**

Customize > Plugins > Add > **Upload plugin**, and choose `ttc-linkedin-plugin.zip`. Or Customize > Plugins > Add > **Add marketplace** and enter `swethasreettc/ttc-claude-plugins`. Code execution must be on (Settings > Capabilities) for the skill's script to run.

## Using it

Give Claude last month's LinkedIn export and the five project knowledge files (brand voice, ICP, content pillars, approved claims, best posts). The skill reads the signals, drafts 12 posts into an xlsx, and stops for your approval before it creates anything in Canva or renders video.

# Build your own AI gateway

Stop passing one API key around in the team chat. Your team's Claude Code talks to one address on your own computer instead. The provider keys stay on that computer. Each person gets their own key and monthly budget, and you can switch off one person without touching the others.

Copy the prompt into Claude Code on the computer that should run the gateway. It can be a MacBook with an M1 chip. The prompt sets the goal and the limits. Your agent picks the tools and the steps.

## The prompt

```text
Build me a private AI gateway on this computer.

GOAL
My team points Claude Code at one private address. The gateway holds the
provider API keys, chooses a working key or provider for each request, and
keeps going when one of them fails or hits its limit.

DONE WHEN
1. Claude Code on this computer, and on a second device in my private network,
   gets a real answer through the gateway.
2. A request without a valid personal key is refused. So is any request from
   outside my private network.
3. Each person has their own key and monthly budget. A used-up budget stops
   only that person. I can revoke one key and the others keep working.
4. When I disable one provider key, the next request still succeeds through
   another key or provider. If I only have one, tell me this is not covered.
5. I can see spend per person for the current month.
6. After a restart and login, it comes back without me doing anything.
7. One command sends my own Claude Code through the gateway, and one command
   brings it back to my normal login.
Prove each point with a test and show me the result. Say "not tested" where
you could not test.

FIXED RULES
- Use API keys from the providers' developer consoles, or a cloud provider.
  Never put a Claude Pro, Max, Ultra or Team login or its token into the
  gateway, and never share one between people. Anthropic does not allow it.
  Everyone keeps their own subscription login in their own Claude Code.
  Read first: https://code.claude.com/docs/en/legal-and-compliance
  Check the same rule for every other provider you add.
- Listen on this computer only (127.0.0.1). Reach other devices through a
  private network such as Tailscale. Never open it to the internet.
- Never show a key in chat, logs or Git. Keep keys in a password manager or
  the system keychain. When you need one, tell me where to enter it.
- Do not log the content of prompts or answers.
- Set a monthly spend limit at the provider too, as a second brake.
- Before you change my Claude Code settings, show me before and after and
  keep a backup.

YOU DECIDE
- The software, how it runs in the background and how it is configured. Check
  this computer first: system, chip, memory, what is already installed.
- Prefer maintained open source with a native build for this computer. Read
  the current documentation, do not work from memory. Two places to start:
  CLIProxyAPI (small, runs natively on Apple Silicon; check whether it can
  enforce budgets per person) and LiteLLM (personal keys with budgets, needs
  a Postgres database). Take something else if it fits better.
- Choose the smallest setup that meets every point under DONE WHEN.

GOOD TO KNOW
- Anthropic sets API limits per organization. Several keys from the same
  organization do not give more capacity. A second provider does.
- A laptop that sleeps takes the gateway down for everyone. Tell me what that
  means for my setup.
- Claude Code connects through ANTHROPIC_BASE_URL and ANTHROPIC_AUTH_TOKEN:
  https://code.claude.com/docs/en/llm-gateway-connect

HOW WE WORK
1. Look around first and change nothing. Then ask me, in one message, only
   what you cannot find out: who uses it, which providers, the budget per
   person and whether this computer stays on.
2. Show me your plan in at most 10 lines with the software, the monthly cost
   and the risks. Wait for my yes.
3. Build it. Fix problems yourself. Ask again only for money, logins or
   anything that is hard to undo.
4. At the end, give me the results for DONE WHEN and one page that covers:
   add a person, remove a person, change a key, update, uninstall.
Answer in my language and explain technical terms in one sentence.
```

## What you need

| What | What for |
|---|---|
| A computer that stays on | It runs the gateway. If it sleeps, the gateway is down for everyone. |
| At least 1 provider API key | Usage is billed per token, separately from a Claude subscription. |
| Tailscale or another private network | Only needed when a second device connects. |

## Why not pool Claude subscriptions?

Anthropic's [consumer terms](https://www.anthropic.com/legal/consumer-terms) do not allow sharing an account login. Its [Claude Code rules](https://code.claude.com/docs/en/legal-and-compliance) require every user to sign in with their own subscription or API key. This gateway therefore runs on API keys, and each person keeps their own subscription for daily work.

As of December 28, 2026.

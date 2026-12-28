# One private address for the Claude login that still has room

Stop handing one Claude login around in the team chat. One person hits the weekly limit while another still has room. Paste the prompt below into Claude Code. Your agent builds that pool on your own computer.

Subscriptions only. Not API keys.

A MacBook with an M1 chip is enough. Your agent picks the tools and the steps.

Check the terms of each account you add. Some providers forbid sharing a login, or sending someone else's use through a subscription.

## The prompt

```text
Build me a private Claude subscription pool on this computer.

GOAL
My team points Claude Code at 1 private address. The pool holds a few
Claude subscription logins that I am allowed to use. For each request it
picks a subscription that still has room. When one hits its limit, the
next request still goes through another.

Subscriptions only. Not API keys.

DONE WHEN
1. Claude Code on this computer, and on a second device in my private
   network, gets a real answer through the pool.
2. The pool uses Claude subscription logins, not API keys. If you cannot
   do this without API keys, stop and tell me. Do not switch.
3. A request without a valid personal key is refused. So is any request
   from outside my private network.
4. When I disable one subscription, the next request still succeeds
   through another. If I only have one, tell me this point is not covered.
5. When one subscription hits its limit, the next request still succeeds
   through another. If you cannot put one at its limit, say this point
   is not tested.
6. I can turn off one person. The others keep working.
7. I can see which subscription is close to its limit this week.
8. If two logins share one limit, you tell me. They do not add room.
9. After a restart and login, the pool comes back without me doing anything.
10. One command sends my own Claude Code through the pool. One command
   brings it back to my normal login.
Prove each point with a test and show me the result. Say "not tested"
where you could not test.

FIXED RULES
- Subscriptions only. Do not put an API key in the pool. Do not offer
  API keys as a fallback.
- I add only logins I am allowed to use. Ask me for them outside the
  chat. Never ask me to paste a password or a token here.
- If the provider's terms forbid sharing that login, or sending other
  people's use through it, say so before you install anything.
- The pool stays on my private network. Never open it to the public
  internet.
- A Mac with an M1 chip is a normal target, not a fallback.
- Show me the plan and wait for my yes before you install or change
  anything.
- Do not print a login, token or key in the chat, in a log I might
  share, or in a file that gets committed.
- Answer me in my language.

YOU DECIDE
- Which software runs the pool.
- How each subscription signs in.
- How a request picks the subscription with room left.
- The steps, as long as the tests above pass.
```

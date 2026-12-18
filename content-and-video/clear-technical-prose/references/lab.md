# Clear technical prose lab

## Scenario

An engineering blog post draft reads: "In today's rapidly evolving cloud ecosystem, caching is a game-changing, seamless solution. Not only does it boost performance, but it also empowers teams. Simply enable Redis and watch your latency drop."

## Task

Rewrite the excerpt to be concrete, honest about trade-offs, and free of AI clichés.

## Acceptance checks

- [ ] Removes all filler openings ("In today's...", "game-changing", "seamless", "Not only... but also", "Simply").
- [ ] States a concrete caching problem, one trade-off (e.g., stale reads / invalidation complexity), and an explicit measurement condition.
- [ ] Marks any unmeasured latency claim as an example or placeholder rather than a real benchmark.

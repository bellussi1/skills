---
name: book-watch-offer-checks
description: Verify book watch and price-digest offers against the exact edition, prior verdicts, owned volumes, and total price including freight, and notify only when the stated notification threshold passes.
category: shopping-monitoring
tags: [shopping-monitoring, books, price-monitoring, offer-verification]
---

# Book watch offer checks

## Treat digest output as leads, not offers

- Treat every book watch, price digest and scheduled search result as an unverified lead until you check the listing itself.

- Read the current watch configuration and shopping profile before you relay a result so the ceiling, language, edition, source exclusions, owned volumes and notification rule come from the current record rather than memory.

- Check the watch state and earlier verdicts for the same listing before you present it again.

- Check the owned volumes and editions in the profile and watch state before you present a find, and drop a standalone volume the user already owns in that edition.

- Keep a set that duplicates an owned volume only when the user explicitly kept that set, do not extend that exception to the standalone volume, and do not ask again once the choice is recorded.

- Drop a listing that an earlier check already discarded and do not present it again as a new find unless the listing itself changed in a way that removes the reason it was discarded.

## Verify the edition before the price

- Confirm the exact ISBN on the listing page or in a clear photo of the edition before you call an offer confirmed.

- Confirm the language, publisher, format and page count match the edition being hunted.

- Reject graded readers, retold versions, abridged editions, adaptations and coloring books even when the title and price look right.

- Treat a missing ISBN, a publisher that does not match the photo or description, or an implausibly low page count as unconfirmed rather than as a match.

- Keep a title level exception to the language rule scoped to that title only and never extend it to other books in the same digest.

## Check the total against the ceiling

- Compare the ceiling with the total price including freight and fees rather than the listing price alone.

- Label the total as estimated when freight was not simulated for the delivery address and say which part is estimated.

- Call an offer within the ceiling only when the verified edition and the total both pass.

- Respect the source exclusions in the current profile and watch configuration even when a digest still contains results from an excluded source.

- Stop at a site block or sign in barrier and label the offer unconfirmed instead of working around the block or guessing the missing fields.

- Record a blocked source as a coverage gap, finish the sources that remain reachable, and report the run as partial coverage rather than failing the whole sweep or retrying the challenge.

## Gate the notification, not just the verdict

- Apply the notification rule as a hard gate separate from how deep or how often the search runs.

- Notify only when every part of that rule passes at once, such as a confirmed edition and language, a confirmed total with freight, and a total inside the ceiling or target and clearly below the import cost or typical price when the rule requires an unmissable opportunity.

- Record silently, without a message, whatever the rule excludes, such as a pending ISBN, language or freight, a price drop that stays above the ceiling or target, a stable known offer, a restock without an unmissable price, a listing that left the site, or blocked coverage.

- Never send a still not worth it update to show the watch ran, because a drop that does not cross the threshold is monitoring data, not news.

- Keep the silent record complete enough that a later crossing can be judged against the earlier price, verdict and coverage gap.

## Present confirmed, pending and discarded separately

- Use this separation when the notification gate passes or the user asked for the current state, and never let a pending or discarded group become a reason to notify on its own.

- Present confirmed offers first with the clickable listing link, the ISBN, the language and the total price with its freight basis.

- Present pending offers in their own group and name the exact field still missing, such as the ISBN, the freight or the publisher check.

- Mention discarded offers only to explain why a digest claim did not survive, and never list them among offers within the ceiling.

- Say plainly when a digest produced no confirmed offer instead of softening a pending or discarded lead into a find.

- Record each new verdict in the watch state so the next run can drop the same listing without rechecking it from scratch.

- Keep the watch read only and never buy a book or contact a seller without approval for the exact item.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Enjoei](https://www.enjoei.com.br/) for used book listings in Brazil. Carry the exact ISBN and edition details into `browser.browse` and verify them on the listing page.

- [Shopee](https://shopee.com.br/) for marketplace book listings in Brazil. Carry the exact ISBN and edition details into `browser.browse` and verify them on the listing page.

- [Mercado Livre](https://www.mercadolivre.com.br/) for marketplace book listings in Brazil. Carry the exact ISBN and edition details into `browser.browse` and verify them on the listing page.

- [OLX](https://www.olx.com.br/) for local used book listings in Brazil. Carry the exact ISBN and edition details into `browser.browse` and verify them on the listing page.

- [Estante Virtual](https://www.estantevirtual.com.br/) for used bookstores in Brazil. Carry the exact ISBN and edition details into `browser.browse` and verify them on the listing page.

## Alternatives for better results

- Search by exact ISBN first and by title second so graded and retold editions with the same title fall away early.

- Check a second listing of the same edition when one seller page leaves the ISBN or publisher unclear.

---
name: shopping-reference-match-checks
description: "Compare product listings against a reference item, required dimensions, available variants and a delivered price limit."
metadata:
  tags: "shopping-monitoring offer-verification product-matching shopping"
---

# Shopping reference match checks

## Extract the whole reference spec

- Apply this amendment alongside the shopping skill whenever the user asks for an item exactly like, the same as, or in the same shape, fit or fabric as a reference piece they own or linked.

- Write down the reference spec before searching, including its negative attributes such as plain with no print, no logo, no pocket or no label when the reference has none and the user said exactly the same.

- Treat a visual difference such as a large print as a spec failure, not a tradeoff to explain after showing the product.

- Carry the full spec, the negatives, the size and the ceiling into every search brief, because the browser task cannot see the reference conversation.

## Anchor the ceiling before searching

- Resolve the price ceiling before the first search, from the user, the shopping profile or the reference item.

- Ask for the ceiling when none is known and alternatives in the category commonly cost far more than the reference item.

- Use the reference item regular price as the provisional anchor when the user proceeds without stating a ceiling, and say that anchor plainly with the first results.

- Keep options well above the anchor out of the lead results until the user confirms a higher ceiling, and mention them only as excluded or when nothing inside the anchor matches.

- Treat a ceiling the user states mid search as a hard filter for every result already gathered, including results about to be shown in a widget.

## Verify the exact variant

- Verify the exact size and colour as selectable on the listing page before recommending any option, including the reference item itself at a promotional price.

- Treat a general in stock status, a size listed in a chart, or another size being available as no evidence for the size the user needs.

- Check promotional and duplicate listings separately, because the discounted listing often has a broken size run while the full price listing still has the size.

- Compare garment measurements across brands instead of size labels when fit is the risk, and give the body measurement thresholds that decide between sizes.

- Recheck size availability live before repeating an earlier recommendation, and correct the recommendation in the same message when the size has gone.

## Present only what passes

- Filter returned products against the spec, ceiling and exact variant before creating any shopping widget, so the card never shows an option the text then has to disown.

- Say plainly when nothing inside the ceiling meets the whole spec, and name what each near option gives up.

- Never call an option identical in specification when any extracted attribute differs, and name the differing attribute instead.

- Rank full matches inside the ceiling first, and show near options that break the spec or ceiling only when no full match exists, labeled with what they give up.

## Practice case

> Find the same jacket in medium for under 60. The listing shows 49.

For a worked example and a failure to check, see [the review notes](references/example.md).

# Lab · Interrupt a disclosure

Use a native button controlling a section. Keep the section state immediate and animate only a decorative chevron. The control remains operable throughout.

```html
<button type="button" aria-expanded="false" aria-controls="details">
  Shipping details <span aria-hidden="true">›</span>
</button>
<section id="details" hidden>Ships in two business days.</section>
<style>
  button span { display: inline-block; transition: transform 160ms ease-out; }
  button[aria-expanded="true"] span { transform: rotate(90deg); }
  @media (prefers-reduced-motion: reduce) {
    button span { transition: none; }
  }
</style>
<script>
  const trigger = document.querySelector('[aria-controls="details"]');
  const panel = document.getElementById('details');
  trigger.addEventListener('click', () => {
    const open = panel.hidden;
    trigger.setAttribute('aria-expanded', String(open));
    panel.hidden = !open;
  });
</script>
```

## Acceptance checks

Start closed. Activate at 0, 40 and 80 ms. The section must end open, expanded must be true and the arrow should finish at 90 degrees. Close using Space with the button focused. Repeat with reduced motion and verify that visibility changes without a delay. If adding programmatic dismissal from within the section, restore focus to the trigger before hiding it.

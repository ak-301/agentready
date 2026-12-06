"""HTML page builders for the Cedar & Co. human site."""

from __future__ import annotations

from html import escape
from typing import Any


def _shell(*, business_name: str, title: str, body: str, error: str | None = None) -> str:
    err = (
        f'<p class="flash" role="alert">{escape(error)}</p>'
        if error
        else ""
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{escape(title)} · {escape(business_name)}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,700&family=Source+Sans+3:wght@400;600&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="/static/site.css" />
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="top">
    <a class="brand" href="/">{escape(business_name)}</a>
    <nav>
      <a href="/services">Services</a>
      <a href="/book">Book</a>
    </nav>
  </header>
  {err}
  <main id="main">
    {body}
  </main>
  <footer class="foot">
    <p>{escape(business_name)} — human website. Agent access is a separate control layer.</p>
  </footer>
  <script src="/static/site.js" defer></script>
</body>
</html>"""


def home_page(*, business_name: str, error: str | None = None) -> str:
    body = f"""
<section class="hero">
  <div class="hero-copy">
    <p class="brand-mark">{escape(business_name)}</p>
    <h1>Clarity for the work ahead</h1>
    <p class="lede">Book a consultation on our site — the same way you always have.</p>
    <div class="cta">
      <a class="btn primary" href="/book">Book a session</a>
      <a class="btn ghost" href="/services">View services</a>
    </div>
  </div>
  <div class="hero-visual" aria-hidden="true"></div>
</section>
"""
    return _shell(business_name=business_name, title="Home", body=body, error=error)


def services_page(
    *,
    business_name: str,
    services: list[dict[str, Any]],
    error: str | None = None,
) -> str:
    cards = []
    for s in services:
        cards.append(
            f"""
<article class="service">
  <h2>{escape(s['name'])}</h2>
  <p>{escape(s.get('summary') or '')}</p>
  <p class="meta">{int(s.get('duration_minutes', 0))} minutes</p>
  <a class="btn primary" href="/book?service_id={escape(s['service_id'])}">Book</a>
</article>"""
        )
    body = f"""
<section class="section">
  <h1>Services</h1>
  <p class="lede">Choose a session. Scheduling stays on this website.</p>
  <div class="service-list">{''.join(cards)}</div>
</section>"""
    return _shell(business_name=business_name, title="Services", body=body, error=error)


def book_page(
    *,
    business_name: str,
    service: dict[str, Any],
    slots: list[dict[str, Any]],
    error: str | None = None,
) -> str:
    options = []
    for slot in slots:
        options.append(
            f'<option value="{escape(slot["slot_start"])}">{escape(slot["slot_start"])}</option>'
        )
    slot_html = (
        "\n".join(options)
        if options
        else '<option value="" disabled selected>No open slots</option>'
    )
    body = f"""
<section class="section narrow">
  <h1>Book {escape(service.get('name', 'session'))}</h1>
  <p class="lede">This form talks only to the business site — not the agent control plane.</p>
  <form class="book-form" method="post" action="/book">
    <input type="hidden" name="service_id" value="{escape(service['service_id'])}" />
    <label>Your name
      <input name="party_name" required maxlength="80" autocomplete="name" />
    </label>
    <label>Available time
      <select name="slot_start" required>
        {slot_html}
      </select>
    </label>
    <button class="btn primary" type="submit" {"disabled" if not slots else ""}>Confirm booking</button>
  </form>
</section>"""
    return _shell(business_name=business_name, title="Book", body=body, error=error)


def success_page(*, business_name: str, booking: dict[str, Any]) -> str:
    body = f"""
<section class="section narrow success">
  <h1>You're booked</h1>
  <p class="lede">{escape(booking.get('service_name', ''))} · {escape(booking.get('slot_start', ''))}</p>
  <p>Confirmation <code>{escape(booking['booking_id'])}</code> for {escape(str(booking.get('party_name', '')))}.</p>
  <form method="post" action="/bookings/{escape(booking['booking_id'])}/cancel">
    <button class="btn ghost" type="submit">Cancel booking</button>
  </form>
  <p><a href="/services">Back to services</a></p>
</section>"""
    return _shell(business_name=business_name, title="Confirmed", body=body)

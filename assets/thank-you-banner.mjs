// Fall fundraiser thank-you bar: shown on every page through December 31, 2026,
// then removed automatically at midnight Central (12:00 a.m. Jan 1, 2027 CST).
export const THANKS_END_TIME = "2027-01-01T06:00:00Z";
export const showThanks = (now = Date.now()) => now < Date.parse(THANKS_END_TIME);

export const THANKS_CSS = '<link rel="stylesheet" href="/assets/thank-you-banner.css?v=3">';
export const THANKS_BANNER =
  '<aside class="ccs-thanks" aria-label="Fall fundraiser thank-you"><div class="ccs-thanks-inner">' +
  '<p class="ccs-thanks-copy"><strong>Thank you<span class="ccs-thanks-fam">, <span class="ccs-thanks-wide">Covenant </span>families</span>!</strong> ' +
  '<span class="ccs-thanks-wide">Together, you raised <b>$54,311</b> for our fall fundraiser and beat our $50,000 goal.</span>' +
  '<span class="ccs-thanks-narrow">You raised <b>$54,311</b> for our <span class="ccs-thanks-fall">fall </span>fundraiser</span></p>' +
  '<a class="ccs-thanks-cta" href="/ways-to-give#sponsors"><span class="ccs-thanks-wide">Meet our&nbsp;</span>Sponsors</a>' +
  '</div></aside>';

// Adds the bar right after <body> (where the old fundraiser bar sat) and its stylesheet to <head>.
export const addThanks = html =>
  html.includes('class="ccs-thanks"') || !/<body\b/i.test(html) ? html :
  html.replace("</head>", THANKS_CSS + "</head>").replace(/(<body\b[^>]*>)/i, `$1${THANKS_BANNER}`);

// Dated page blocks: content that switches on its own at a set time.
// Mark the two versions in a page as
//   <!--NAME:before-->…<!--/NAME:before-->   shown until AT
//   <!--NAME:after-->…<!--/NAME:after-->     shown from AT on
// Add &NAME=before or &NAME=after to a preview link to review either version early.
// To change a date, edit it here and redeploy.

export const WINDOWS = {
  // 2027–2028 tuition & fees go live December 15, 2026, 12:00 a.m. Central.
  tuition: "2026-12-15T06:00:00Z",
  // Open House invite comes down after the event: January 14, 2027, 6:30 p.m. Central.
  openhouse: "2027-01-15T00:30:00Z",
};

const STATES = ["before", "after"];
export const windowState = (name, now = Date.now()) => (now >= Date.parse(WINDOWS[name]) ? "after" : "before");
export const pickDatedBlocks = (html, url, isPreview, now = Date.now()) =>
  Object.keys(WINDOWS).reduce((out, name) => {
    if (!out.includes(`<!--${name}:`)) return out;
    const asked = isPreview && url.searchParams.get(name);
    const keep = STATES.includes(asked) ? asked : windowState(name, now);
    const drop = keep === "before" ? "after" : "before";
    return out.replace(new RegExp(`[ \\t]*<!--${name}:${drop}-->[\\s\\S]*?<!--\\/${name}:${drop}-->\\n?`, "g"), "");
  }, html);

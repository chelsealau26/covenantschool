// New Student Application "Apply Now" buttons: hidden until online applications reopen.
// Blocks ship in two versions:
//   <!--apply:closed-->…<!--/apply:closed-->  before OPEN_TIME (call the school office)
//   <!--apply:open-->…<!--/apply:open-->      from OPEN_TIME on (Apply Now → FACTS)
// Add &apply=open or &apply=closed to a preview link to review either version early.
// To change the date, edit it here and redeploy.

// January 15, 2027, 12:00 a.m. America/Chicago (CST).
export const OPEN_TIME = "2027-01-15T06:00:00Z";

const STATES = ["closed", "open"];
export const applyState = (now = Date.now()) => (now >= Date.parse(OPEN_TIME) ? "open" : "closed");
export const applyStateFor = (url, isPreview, now = Date.now()) => {
  const asked = isPreview && url.searchParams.get("apply");
  return STATES.includes(asked) ? asked : applyState(now);
};
export const pickApplyVersion = (html, state) =>
  STATES.filter(s => s !== state).reduce(
    (out, s) => out.replace(new RegExp(`[ \\t]*<!--apply:${s}-->[\\s\\S]*?<!--\\/apply:${s}-->\\n?`, "g"), ""), html);

export function isDue(target, date) {
  if (target.enabled === false) return false;
  if (!target.minutes.includes(date.getUTCMinutes())) return false;
  if (target.hours && !target.hours.includes(date.getUTCHours())) return false;
  if (target.weekdays && !target.weekdays.includes(date.getUTCDay())) return false;
  return true;
}

export function dueTargets(targets, time) {
  const date = new Date(time);
  return targets.filter((target) => isDue(target, date));
}

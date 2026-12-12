// Check every mapped record before it goes anywhere. Bad records are kept, with the reasons.
const DEPARTMENTS = ['warehouse', 'finance', 'marketing', 'sales', 'it'];
const seen = new Set();
return $input.all().map(({ json: r }) => {
  const problems = [];
  if (!/^[a-z][a-z0-9.\-]{1,30}$/.test(r.username)) problems.push(`username '${r.username}' isn't allowed by the directory`);
  if (!DEPARTMENTS.includes(r.department)) problems.push('no department');
  if (!r.start_date) problems.push('start date not understood');
  if (!r.badge) problems.push('no badge in the facilities list');
  if (seen.has(r.employee_no)) problems.push('duplicate row in the HR export');
  seen.add(r.employee_no);
  return { json: { ...r, problems } };
});

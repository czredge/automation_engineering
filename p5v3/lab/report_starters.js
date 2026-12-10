// One summary for whoever ran the import: what was created, and what needs a person.
const valid = $('Validate').all().filter(i => i.json.problems.length === 0);
const created = $('Create user').all().map((i, n) => ({ username: valid[n].json.username, status: i.json.statusCode, detail: i.json.body.detail ?? 'created' }));
const needs_a_person = $('Validate').all().filter(i => i.json.problems.length).map(i => ({ employee_no: i.json.employee_no, username: i.json.username, problems: i.json.problems }));
return [{ json: { created, needs_a_person } }];

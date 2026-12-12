// Who approves for each department (from the HR list; fictional)
const MANAGERS = { warehouse: 'dana.kim', finance: 'maria.chen', marketing: 'sam.patel', it: 'ana.ruiz', sales: 'jordan.lee' };
const f = $input.first().json;
const requester = f['Your username'].trim().toLowerCase();
const res = await this.helpers.httpRequest({ url: `http://localhost:8100/users/${requester}`,
  headers: { Authorization: 'Bearer ' + $env.DIRECTORY_TOKEN }, json: true });
const manager = MANAGERS[res.department];
if (!manager) throw new Error(`no manager listed for department ${res.department}`);
return [{ json: { requester, requester_email: res.email, department: res.department, laptop: f['Laptop'],
  reason: f['Why do you need it?'], manager, manager_email: `${manager}@larkfield.example` } }];

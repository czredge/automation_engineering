// Prepare an access request: check what's asked for, find the approver (fictional department managers).
// A request we won't take is a normal outcome, not an error: say why, and let the workflow answer the requester.
const ALLOWED = ['vpn-users', 'finance', 'sales', 'warehouse'];
const MANAGERS = { warehouse: 'dana.kim', finance: 'maria.chen', marketing: 'sam.patel', it: 'ana.ruiz', sales: 'jordan.lee' };
const f = $input.first().json;
const username = f['Your username'].trim().toLowerCase(), group = f['Access'];
const base = { request_id: 'AR-' + $execution.id, username, group, reason: f['Why do you need it?'] };
const refuse = (why, email) => [{ json: { ...base, refused: why, email: email || 'it-ops@larkfield.example' } }];
if (!ALLOWED.includes(group)) return refuse(`${group} can't be requested here`);
let user;
try {
  user = await this.helpers.httpRequest({ url: `http://localhost:8100/users/${username}`, headers: { Authorization: 'Bearer ' + $env.DIRECTORY_TOKEN }, json: true });
} catch (e) {
  if (e.httpCode == 404 || /404/.test(e.message)) return refuse(`there is no account called ${username}`);
  throw e;                                         // the directory is down or broken: that IS an error
}
if (!user.enabled) return refuse(`${username} is a disabled account`);
const manager = MANAGERS[user.department];
if (!manager) return refuse(`no approver for department ${user.department}`, user.email);
if (manager === username) return refuse('you can\'t approve your own request', user.email);
return [{ json: { ...base, refused: '', email: user.email, manager, manager_email: `${manager}@larkfield.example` } }];

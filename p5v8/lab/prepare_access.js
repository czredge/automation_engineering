// Prepare an access request: check what's asked for, find the approver (fictional department managers)
const ALLOWED = ['vpn-users', 'finance', 'sales', 'warehouse'];
const MANAGERS = { warehouse: 'dana.kim', finance: 'maria.chen', marketing: 'sam.patel', it: 'ana.ruiz', sales: 'jordan.lee' };
const f = $input.first().json;
const username = f['Your username'].trim().toLowerCase(), group = f['Access'];
if (!ALLOWED.includes(group)) throw new Error(`group ${group} can't be requested here`);
const user = await this.helpers.httpRequest({ url: `http://localhost:8100/users/${username}`, headers: { Authorization: 'Bearer ' + $env.DIRECTORY_TOKEN }, json: true });
if (!user.enabled) throw new Error(`${username} is a disabled account`);
const manager = MANAGERS[user.department];
if (!manager) throw new Error(`no approver for department ${user.department}`);
if (manager === username) throw new Error('you can\'t approve your own request');
return [{ json: { request_id: 'AR-' + $execution.id, username, email: user.email, group, reason: f['Why do you need it?'], manager, manager_email: `${manager}@larkfield.example` } }];

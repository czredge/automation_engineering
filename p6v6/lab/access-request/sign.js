// Sign the approval, so the provisioner can tell it came from this workflow after a real approval
const crypto = require('crypto');
const r = $('Prepare request').first().json;
const approval = { approved_at: new Date().toISOString().slice(0, 19) + 'Z', approved_by: r.manager, group: r.group, request_id: r.request_id, username: r.username };  // keys in sorted order
const signature = crypto.createHmac('sha256', $env.ACCESS_APPROVAL_SECRET).update(JSON.stringify(approval)).digest('hex');
return [{ json: { ...approval, signature } }];

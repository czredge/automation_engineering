// Check the help desk's signature before trusting anything (first try)
const crypto = require('crypto');
const item = $input.first().json;
const ts = item.headers['x-timestamp'], sig = item.headers['x-signature'];
const body = JSON.stringify(item.body);
const expected = 'sha256=' + crypto.createHmac('sha256', $env.HELPDESK_WEBHOOK_SECRET).update(ts + '.' + body).digest('hex');
if (sig !== expected || Math.abs(Date.now() / 1000 - Number(ts)) > 300) throw new Error('bad or old signature');
return [{ json: item.body.ticket }];

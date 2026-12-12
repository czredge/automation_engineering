// Check the help desk's signature over the raw body, exactly as sent (the Webhook node keeps it: Options > Raw Body)
const crypto = require('crypto');
const item = $input.first();
const ts = item.json.headers['x-timestamp'], sig = item.json.headers['x-signature'] || '';
const raw = await this.helpers.getBinaryDataBuffer(0, 'data');
const expected = 'sha256=' + crypto.createHmac('sha256', $env.HELPDESK_WEBHOOK_SECRET).update(ts + '.').update(raw).digest('hex');
const ok = sig.length === expected.length && crypto.timingSafeEqual(Buffer.from(sig), Buffer.from(expected));
if (!ok || Math.abs(Date.now() / 1000 - Number(ts)) > 300) throw new Error('bad or old signature');
return [{ json: JSON.parse(raw.toString()).ticket }];

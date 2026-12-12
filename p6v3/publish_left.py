"""HR side: announce that someone has left. python publish_left.py <username> <requested by> [event id]   (the same id = the same event sent again)"""
import json, sys, uuid, datetime, pika
from hr_events import connect
event = {"event_id": sys.argv[3] if len(sys.argv) > 3 else str(uuid.uuid4())[:8], "type": "employee.left", "username": sys.argv[1], "requested_by": sys.argv[2],
         "occurred_at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}
conn, ch = connect(); ch.confirm_delivery()
ch.basic_publish("hr.events", "", json.dumps(event), pika.BasicProperties(delivery_mode=2, message_id=event["event_id"]))
print("published:", json.dumps(event)); conn.close()

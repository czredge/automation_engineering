"""Add a person's action to the audit trail: python note.py <request id> <action> <who> <detail>"""
import sys
from access_mq import connect, audit
conn, ch = connect(); audit(ch, *sys.argv[1:5]); conn.close(); print("recorded")

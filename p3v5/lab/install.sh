#!/bin/sh
# Install the weekly report and its systemd units (run as root on the lab VM).
set -e
id reports >/dev/null 2>&1 || useradd --system --home /opt/weekly-report --shell /usr/sbin/nologin reports
install -d -o reports -g reports /opt/weekly-report /srv/reports /srv/reports/inbox /srv/reports/processed
install -m 644 ../weekly/weekly_report.py ../weekly/email.txt.j2 /opt/weekly-report/   # from the previous lab
cp ../weekly/tickets.csv /srv/reports/tickets.csv && chown reports: /srv/reports/tickets.csv
install -m 644 weekly-report.service weekly-report.timer weekly-report-inbox.path weekly-report-import.service /etc/systemd/system/
systemctl daemon-reload
systemctl enable --now weekly-report.timer weekly-report-inbox.path

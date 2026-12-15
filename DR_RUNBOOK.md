# Disaster Recovery Run-book (Template)

## 1. Purpose and scope
This run-book describes how the team assesses a database outage, protects evidence,
restores service, and verifies recovery. It must be customized and approved for the
actual environment.

## 2. Roles
- Incident lead: coordinates decisions and communications.
- DBA: assesses database state and performs approved recovery operations.
- Application owner: validates application functionality.
- Communications contact: sends stakeholder updates.

## 3. Recovery objectives
Record approved values before use:
- RTO (target time to restore service): **[fill in]**
- RPO (maximum acceptable data loss): **[fill in]**
- Primary database / service: **[fill in]**
- Standby database / service: **[fill in]**
- Backup location and access procedure: **[fill in]**

## 4. Detection and assessment
1. Record alert time, symptoms, affected services, and recent changes.
2. Run the approved health check and review database/host monitoring.
3. Determine whether the issue is application, network, host, storage, or database related.
4. Preserve relevant logs and notify the incident lead.
5. Do not initiate failover until the incident lead and DBA confirm the recovery decision.

## 5. Recovery decision
- If the primary is healthy but an application component failed, follow the application
  recovery procedure; do not fail over the database unnecessarily.
- If the primary is unavailable, assess standby health, redo/apply lag, and possible data loss.
- If no usable standby exists, identify the latest valid RMAN backup and archived redo coverage.
- Obtain the required approval and record the decision and expected RPO impact.

## 6. Restore/recovery from RMAN
1. Confirm the target host, Oracle version, storage capacity, and backup access.
2. Inventory available backup pieces, control-file autobackups, and archived logs.
3. Validate backup readability and select the recovery point approved by the incident lead.
4. Follow the version-specific Oracle RMAN restore and recover procedure.
5. Open the database using the approved recovery procedure.
6. Record commands, logs, timestamps, and any unrecoverable gap.

## 7. Standby role transition
1. Confirm that the standby is available and identify the last applied redo.
2. Assess data-loss exposure against the approved RPO.
3. Obtain authorization from the incident lead.
4. Execute the Oracle-version-specific Data Guard Broker or documented role-transition
   procedure. Do not improvise commands during an incident.
5. Verify database role, open mode, services, and application connectivity.
6. Keep the former primary isolated until it is safely reinstated.

## 8. Validation and return to service
- Confirm database open mode and expected role.
- Run health checks and verify critical schemas/objects.
- Ask application owners to complete read/write and reporting smoke tests.
- Confirm materialized-view refresh status and reporting freshness.
- Monitor errors, performance, and replication/backup status.
- Announce service restoration only after validation.

## 9. After-action review
Record timeline, root cause, data loss (if any), RTO/RPO achieved, gaps, corrective actions,
owners, and due dates. Schedule a follow-up restore/failover rehearsal.

## 10. Contacts and environment-specific details
Store approved on-call contacts, escalation paths, hostnames, service names, vault references,
and change-ticket links in the organization's controlled documentation system.

# Logical standby planning checklist

A logical standby applies SQL changes and can support selected workloads, but it is not
a universal replacement for a physical standby. Check datatype, object, and SQL support
for your Oracle release before choosing this design.

- Confirm that all required tables and datatypes are supported for SQL Apply.
- Identify unsupported objects and define how they will be handled.
- Validate supplemental logging and key requirements.
- Build the logical standby using the version-specific Oracle documentation.
- Start SQL Apply and monitor apply errors and lag.
- Validate reporting/application behavior and data consistency.
- Rehearse role transition and document limitations.

Use a physical standby where broad physical fidelity is the main requirement.

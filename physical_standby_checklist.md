# Physical standby planning checklist

A physical standby maintains a block-for-block copy of the primary database using redo
transport and apply. Exact setup commands depend on Oracle release, architecture,
storage, encryption, and licensing.

- Confirm primary/standby Oracle versions, patch levels, platform compatibility, and capacity.
- Define unique DB_UNIQUE_NAME values and database roles.
- Plan network connectivity, Oracle Net aliases, listener configuration, and secure authentication.
- Configure and validate redo transport destinations and standby redo logs.
- Choose protection mode and document acceptable data-loss exposure.
- Create the standby using an Oracle-supported duplicate/restore procedure.
- Start managed recovery and verify redo transport/apply lag.
- Test switchover and failover only under an approved lab/change procedure.
- Document broker usage if Data Guard Broker is selected.

Do not paste production passwords or private connection strings into this template.

# Kernel monitoring

Phase 5 currently performs a simple `dmesg` access check from the Host PC over SSH. A live watcher or fault-injection test should be added only after confirming target permissions and an approved safe test method. Writing arbitrary messages to `/dev/kmsg` is not included in this starter.

#!/bin/sh
# Recreate only the measurement mailbox and public RAM status after boot.
case "${1:-}" in
  start) exec /bin/sh /koolshare/scripts/ss_latency.sh status >/dev/null ;;
  *) exit 0 ;;
esac

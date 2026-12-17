"""Basic target Linux checks, using simple remote shell commands."""

def system_info(conn):
    checks = {
        'hostname': 'hostname',
        'kernel': 'uname -r',
        'architecture': 'uname -m',
        'os': 'uname -s',
        'uptime': 'uptime',
        'cpu_cores': 'getconf _NPROCESSORS_ONLN',
        'memory': "awk '/MemTotal/ {print $2 " " $3}' /proc/meminfo",
        'python': 'python3 --version 2>&1',
    }
    result = {}
    for name, command in checks.items():
        r = conn.run(command)
        result[name] = r.out.strip() if r.rc == 0 else 'NOT AVAILABLE: ' + r.err.strip()
    return result

def device_exists(conn, path):
    import shlex
    r = conn.run('test -e ' + shlex.quote(path))
    return r.rc == 0

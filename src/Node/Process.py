# pypurs: raw
import asyncio
import os
import resource
import signal
import sys
import time

_START_TIME = time.monotonic()
_EXIT_CODE = [None]
_TITLE = [sys.argv[0] if sys.argv else "python"]
_UNCAUGHT_CB = [None]


class _ProcessEmitter:
    def __init__(self):
        self._listeners = {}

    def on(self, ev, cb):
        self._listeners.setdefault(ev, []).append(cb)
        return self

    def once(self, ev, cb):
        def _wrap(*args):
            self.off(ev, _wrap)
            return cb(*args)

        return self.on(ev, _wrap)

    def off(self, ev, cb):
        lst = self._listeners.get(ev, [])
        if cb in lst:
            lst.remove(cb)
        return self

    def emit(self, ev, *args):
        lst = list(self._listeners.get(ev, []))
        for cb in lst:
            cb(*args)
        return bool(lst)


process = _ProcessEmitter()


def abortImpl():
    os.abort()


def argv():
    return [sys.executable, *sys.argv]


def argv0():
    return sys.argv[0] if sys.argv else sys.executable


channelRefImpl = None
channelUnrefImpl = None


def chdirImpl(d):
    os.chdir(d)


def config():
    return {}


def connected():
    return False


def cpuUsage():
    ru = resource.getrusage(resource.RUSAGE_SELF)
    return {"user": int(ru.ru_utime * 1_000_000), "system": int(ru.ru_stime * 1_000_000)}


def cpuUsageDiffImpl(prev):
    cur = cpuUsage()
    return {"user": cur["user"] - prev["user"], "system": cur["system"] - prev["system"]}


def cwd():
    return os.getcwd()


debugPort = 9229
disconnectImpl = None


def getEnv():
    return dict(os.environ)


def unsafeGetEnv():
    return os.environ


def setEnvImpl(k, v):
    os.environ[k] = v


def unsetEnvImpl(k):
    os.environ.pop(k, None)


def execArgv():
    return []


def execPath():
    return sys.executable


def exit():
    sys.exit(_EXIT_CODE[0] if _EXIT_CODE[0] is not None else 0)


def exitImpl(code):
    sys.exit(code)


def setExitCodeImpl(code):
    _EXIT_CODE[0] = code


def getExitCodeImpl():
    return _EXIT_CODE[0]


def getGidImpl():
    return os.getgid()


def getUidImpl():
    return os.getuid()


def hasUncaughtExceptionCaptureCallback():
    return _UNCAUGHT_CB[0] is not None


def killImpl(pid_val):
    os.kill(pid_val, signal.SIGTERM)


def killStrImpl(pid_val, sig):
    s = getattr(signal, sig, signal.SIGTERM)
    os.kill(pid_val, s)


def killIntImpl(pid_val, sig_int):
    os.kill(pid_val, sig_int)


def memoryUsage():
    ru = resource.getrusage(resource.RUSAGE_SELF)
    rss = ru.ru_maxrss
    return {"rss": rss, "heapTotal": rss, "heapUsed": rss, "external": 0, "arrayBuffers": 0}


def memoryUsageRss():
    return memoryUsage()["rss"]


def nextTickImpl(cb):
    try:
        asyncio.get_running_loop().call_soon(cb)
    except RuntimeError:
        cb()


def nextTickCbImpl(cb, args):
    try:
        asyncio.get_running_loop().call_soon(cb, args)
    except RuntimeError:
        cb(args)


pid = os.getpid()
platformStr = sys.platform
ppid = os.getppid()


def resourceUsage():
    return {}


def sendImpl(_m, _h):
    return False


def sendOptsImpl(_m, _h, _o):
    return False


def sendCbImpl(_m, _h, _c):
    return False


def sendOptsCbImpl(_m, _h, _o, _c):
    return False


def setUncaughtExceptionCaptureCallbackImpl(cb):
    _UNCAUGHT_CB[0] = cb


def clearUncaughtExceptionCaptureCallback():
    _UNCAUGHT_CB[0] = None


stdin = sys.stdin.buffer
stdout = sys.stdout.buffer
stderr = sys.stderr.buffer
stdinIsTTY = sys.stdin.isatty()
stdoutIsTTY = sys.stdout.isatty()
stderrIsTTY = sys.stderr.isatty()


def getTitle():
    return _TITLE[0]


def setTitleImpl(v):
    _TITLE[0] = v


def uptime():
    return time.monotonic() - _START_TIME


version = f"v{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"

"""Windows Job Object limits for disposable reference-service descendants."""

import ctypes as ct
from ctypes import wintypes as wt


class BasicLimits(ct.Structure):
    _fields_ = [
        ("process_time", ct.c_longlong), ("job_time", ct.c_longlong),
        ("flags", wt.DWORD), ("min_working_set", ct.c_size_t),
        ("max_working_set", ct.c_size_t), ("active_processes", wt.DWORD),
        ("affinity", ct.c_size_t), ("priority", wt.DWORD), ("scheduling_class", wt.DWORD),
    ]


class ExtendedLimits(ct.Structure):
    _fields_ = [
        ("basic", BasicLimits), ("io_counters", ct.c_ulonglong * 6),
        ("process_commit_limit", ct.c_size_t), ("job_commit_limit", ct.c_size_t),
        ("peak_process_commit", ct.c_size_t), ("peak_job_commit", ct.c_size_t),
    ]


class CpuLimits(ct.Structure):
    _fields_ = [("flags", wt.DWORD), ("rate", wt.DWORD)]


class ReferenceJob:
    def __init__(self, cpu_rate, memory_bytes):
        if not 1 <= cpu_rate <= 10_000 or memory_bytes < 1:
            raise ValueError("invalid job limits")
        api = ct.WinDLL("kernel32", use_last_error=True)

        def bind(name, result, *args):
            func = getattr(api, name)
            func.restype = result
            func.argtypes = args
            return func

        self._close = bind("CloseHandle", wt.BOOL, wt.HANDLE)
        self._open = bind("OpenProcess", wt.HANDLE, wt.DWORD, wt.BOOL, wt.DWORD)
        self._assign = bind("AssignProcessToJobObject", wt.BOOL, wt.HANDLE, wt.HANDLE)
        self._set = bind(
            "SetInformationJobObject", wt.BOOL, wt.HANDLE, ct.c_int, ct.c_void_p, wt.DWORD,
        )
        self._query = bind(
            "QueryInformationJobObject", wt.BOOL, wt.HANDLE, ct.c_int, ct.c_void_p,
            wt.DWORD, ct.c_void_p,
        )
        create = bind("CreateJobObjectW", wt.HANDLE, ct.c_void_p, wt.LPCWSTR)
        self.handle = self._expect(create(None, None))
        try:
            cpu = CpuLimits(0x1 | 0x4, cpu_rate)
            memory = ExtendedLimits()
            memory.basic.flags = 0x200 | 0x2000
            memory.job_commit_limit = memory_bytes
            self._expect(self._set(self.handle, 15, ct.byref(cpu), ct.sizeof(cpu)))
            self._expect(self._set(self.handle, 9, ct.byref(memory), ct.sizeof(memory)))
        except Exception:
            self.__exit__(None, None, None)
            raise

    @staticmethod
    def _expect(value):
        if not value:
            raise ct.WinError(ct.get_last_error())
        return value

    def attach(self, pid):
        """Attach a caller-owned child waiting for work."""
        handle = self._expect(self._open(0x100 | 0x1 | 0x400, False, pid))
        try:
            self._expect(self._assign(self.handle, handle))
        finally:
            self._close(handle)

    def snapshot(self):
        cpu, memory = CpuLimits(), ExtendedLimits()
        for kind, value in ((15, cpu), (9, memory)):
            self._expect(
                self._query(self.handle, kind, ct.byref(value), ct.sizeof(value), None),
            )
        return {
            "cpu_rate": cpu.rate,
            "commit_cap_bytes": memory.job_commit_limit,
            "peak_job_commit_bytes": memory.peak_job_commit,
            "peak_process_commit_bytes": memory.peak_process_commit,
        }

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        if self.handle:
            self._close(self.handle)
            self.handle = None

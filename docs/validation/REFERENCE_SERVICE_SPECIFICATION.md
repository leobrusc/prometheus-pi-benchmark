# Reference service specification

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

## Authorization and implementation

The researcher explicitly authorized implementing, versioning and running local synthetic service tests with caps scoped to child processes. Source acquisition, private AETHON matching, detector training and final scientific approval remain outside this authorization.

The instrument is an owned child process with no socket, using bounded newline-delimited JSON over local pipes. Frames contain nonnegative integer identifiers, bounded text and absolute monotonic deadlines. The driver assigns unique IDs per session. Input is validated before admission. A bounded queue and one worker implement deterministic 32-bin casefolded text counts and a fixed synthetic linear score, with configurable repeat count for CPU cost. Rejections, arrival and queue timeouts, worker failures and successful decisions have explicit status values. EOF drains bounded work, with a parent cleanup watchdog for nonresponsive children. The service produces structured records on stdout and no classifier model is loaded.

The driver uses independent scheduled arrivals, a separate pipe writer and receipt thread. It records one outcome per intended arrival even on transport failure or missing replies. Limited qualification uses batch one, a queue of eight, a driver queue of 64, and a proposed deadline of 10 ms. A versioned integration test covers the local process path. The fixed arithmetic is a qualification instrument, from which security or real-detector capacity cannot be inferred. [Instrumentation](END_TO_END_INSTRUMENTATION_REPORT.md) · [Workload](REFERENCE_WORKLOAD_QUALIFICATION.md)

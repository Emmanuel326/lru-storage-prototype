# lru-storage-prototype

A pedagogical implementation of a storage data plane, focusing on block-level I/O, cache coherence (write-through), and memory management in Python.

## The Goal
This project is an exploration of storage engine internals. By avoiding high-level abstractions and focusing on raw I/O flow, this prototype serves as a sandbox for understanding:
- **Block-level I/O patterns:** Handling fixed-size data buffers.
- **Cache eviction strategies:** Implementation of LRU (Least Recently Used) policies.
- **Data Path Design:** Separating the caching layer from the physical backend storage.

## Architecture
The data plane is designed as a synchronous, single-threaded pipeline to allow for deterministic testing of storage logic:

```text
[ Application ]
       |
       v
[ Write-Through Cache ] <---> (LRU Policy)
       |
       v
[ Disk Backend Simulation ] ---> (storage.bin)

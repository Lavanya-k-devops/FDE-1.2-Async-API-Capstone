# FDE Level 1.2 – Advanced Python & Async

## Mini-capstone: Sequential vs Concurrent API Execution

### Objective
Compare sequential and concurrent execution of 10 mock API calls using Python `asyncio`.

### Concepts demonstrated
- Synchronous flow inside an async program
- Coroutines using `async def`
- `await` and non-blocking waits
- `asyncio.gather()` for concurrent execution
- Exception handling and result validation
- `time.perf_counter()` for elapsed-time measurement

### Project structure
```text
FDE_1.2_Async_API_Capstone/
├── src/
│   └── async_api_comparison.py
├── results/
│   └── execution_results.txt
└── README.md
```

### Requirements
- Python 3.9 or later
- No third-party packages required

### Run the project
From the project root:

```bash
python src/async_api_comparison.py
```

### How it works
1. `fetch_api()` simulates an API request with `await asyncio.sleep(1)`.
2. `run_sequential()` awaits each endpoint one by one.
3. `run_concurrent()` passes all endpoint coroutines to `asyncio.gather()`.
4. Both approaches record elapsed time and return individual results.
5. The final report counts successful responses and compares execution time.

### Sample execution result
The measured time depends on the machine and runtime environment. A typical result is:

```text
Total API Endpoints: 10

Sequential Execution:
Successful APIs: 10/10
Execution Time: approximately 10 seconds

Concurrent Execution:
Successful APIs: 10/10
Execution Time: approximately 1 second

Validation: PASSED – all API calls succeeded in both modes.
```

### Expected outcome
All 10 mock API calls should succeed in both execution modes. Concurrent execution should be faster because the simulated waits overlap.

### Important note
This project uses mock API calls; it does not contact real external API endpoints. In a production integration, `fetch_api()` would use an asynchronous HTTP client such as `httpx.AsyncClient` or `aiohttp`.

### Learning takeaway
For I/O-bound operations, asynchronous concurrency can reduce total waiting time by allowing multiple requests to progress while earlier requests are waiting for responses.

# jsave

jsave is a lightweight Python library for sequential data logging.  
It stores records in `.ndjson` files and automatically manages:

- **Backups** — timestamped snapshot copies created after a configurable number of writes.
- **Truncation** — keep files from growing indefinitely by retaining only the most recent N lines.
- **Simple schema definition** — define tables with fixed columns and append rows safely.

jsave is perfect for frequent single-line writes, simpler than SQL and lighter than pandas + CSV

---

## Installation

Install directly from GitHub:

```bash
pip install git+https://github.com/fstroes/jsave.git

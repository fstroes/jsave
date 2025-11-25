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
```

```python
from jsave import define_space

# Create a directory called "mydata"
space = define_space("mydata")

# Create a table with defined columns
logs = space.newfile("logs", columns=["run_id", "random_seed", "alha_estimate", "beta_estimate"])

# Optional: control backups and file size
logs.set_options(
    max_length=1000,   # keep last 1000 lines
    max_backups=5,     # keep max 5 backups
    backup_after=50    # create a backup after 50 new writes
)

# Write some rows
logs.write(event="run_id", value=1)
logs.write(event="random_seed", value=111)
logs.write(event="alpha_estimate", value=10.0)
logs.write(event="beta_estimate", value=0.5)
```


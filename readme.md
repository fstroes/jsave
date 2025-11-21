# jsave

jsave is a lightweight Python library for sequential data logging.  
It stores records in `.ndjson` files and automatically manages:

- **Backups** — timestamped snapshot copies created after a configurable number of writes.
- **Truncation** — keep files from growing indefinitely by retaining only the most recent N lines.
- **Simple schema definition** — define tables with fixed columns and append rows safely.

## Example

```python
from jsave import define_space

space = define_space("mydata")

logs = space.newfile("logs", columns=["event", "value"])
logs.set_options(max_length=1000, max_backups=5, backup_after=50)

logs.write(event="start", value=1)
logs.write(event="update", value=42)

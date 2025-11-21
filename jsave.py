import os
import json
import glob
from datetime import datetime
from collections import namedtuple

_TableConfig = namedtuple('TableConfig', ['name', 'columns', 'max_length', 'max_backups', 'backup_after'])

def define_space(name, dir=None):
    path = os.path.abspath(dir or '.')
    space_path = os.path.join(path, name)
    os.makedirs(space_path, exist_ok=True)
    return Space(space_path)

class Space:
    def __init__(self, path):
        self.path = path
        self.tables = {}

    def newfile(self, name, columns):
        if name in self.tables:
            raise ValueError(f"Table '{name}' already defined.")
        table = Table(self.path, name, columns)
        self.tables[name] = table
        return table

    def __getattr__(self, name):
        return self.tables.get(name)

class Table:
    def __init__(self, base_dir, name, columns):
        if '/' in name or '\\' in name:
            raise ValueError("Slashes are not allowed in table names.")
        self.name = name
        self.columns = columns
        self.data_path = os.path.join(base_dir, f"{name}.ndjson")
        self.options = _TableConfig(name, columns, None, 3, 1)

        # Create file if it doesn't exist
        if not os.path.exists(self.data_path):
            with open(self.data_path, 'w') as f:
                pass

    def set_options(self, max_length=None, max_backups=3, backup_after=1):
        self.options = self.options._replace(
            max_length=max_length,
            max_backups=max_backups,
            backup_after=backup_after,
        )

    def _line_count(self, file_path):
        with open(file_path, 'r') as f:
            return sum(1 for _ in f)

    def _get_latest_backup_info(self):
        backups = sorted(glob.glob(self.data_path.replace(".ndjson", "_backup_*.ndjson")))
        if not backups:
            return (0, 0)  # no backups
        latest = backups[-1]
        latest_lines = self._line_count(latest)
        return (latest_lines, len(backups))

    def write(self, **kwargs):
        for key in kwargs:
            if key not in self.columns:
                raise ValueError(f"Invalid column '{key}'. Valid: {self.columns}")

        line = json.dumps(kwargs)

        # Write line
        with open(self.data_path, 'a') as f:
            f.write(line + '\n')

        # Determine backup needs
        latest_lines, backup_count = self._get_latest_backup_info()
        total_lines = self._line_count(self.data_path)
        new_lines = total_lines - latest_lines

        if self.options.backup_after and new_lines >= self.options.backup_after:
            self._create_backup(total_lines)

        if self.options.max_length and total_lines > self.options.max_length:
            self._truncate(total_lines)

    def _create_backup(self, total_lines):
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_%f')
        backup_name = f"{self.name}_backup_{timestamp}.ndjson"
        backup_path = os.path.join(os.path.dirname(self.data_path), backup_name)
        with open(self.data_path, 'r') as fsrc, open(backup_path, 'w') as fdst:
            fdst.writelines(fsrc)

        # Remove old backups
        backups = sorted(glob.glob(self.data_path.replace(".ndjson", "_backup_*.ndjson")))
        excess = len(backups) - self.options.max_backups
        for old_backup in backups[:excess]:
            os.remove(old_backup)

    def _truncate(self, total_lines):
        keep = self.options.max_length
        with open(self.data_path, 'r') as f:
            lines = f.readlines()[-keep:]
        with open(self.data_path, 'w') as f:
            f.writelines(lines)

    def delete_table(self, i_am_sure=False):
        if not i_am_sure:
            raise RuntimeError("Pass i_am_sure=True to confirm deletion.")
        os.remove(self.data_path)
        for backup in glob.glob(self.data_path.replace(".ndjson", "_backup_*.ndjson")):
            os.remove(backup)

# Dispection — Reusable Scripts

This directory contains **reusable modules** that AI agents can invoke instead of
writing boilerplate code every time. Each script is production-ready, well-documented,
and follows the project's token-efficient patterns.

## Available Modules

### Python Modules (`scripts/python/`)

| Module | Purpose | Key Functions |
|--------|---------|---------------|
| `parse_args.py` | Argument parsing boilerplate | `get_parser()`, `parse_args()` |
| `file_utils.py` | Common file I/O operations | `safe_read()`, `safe_write()`, `file_hash()`, `ensure_dir()`, `backup_file()` |
| `validators.py` | Input validation | `validate_email()`, `validate_url()`, `validate_integer()`, `validate_positive_integer()`, `validate_choice()`, `sanitize_path()` |

### How to Use

#### From Python

```python
# Import
from dispection.scripts.python.parse_args import get_parser, parse_args
from dispection.scripts.python.file_utils import safe_read, safe_write, file_hash
from dispection.scripts.python.validators import validate_email, validate_url

# Parse arguments
parser = get_parser("My task description")
args = parser.parse_args()  # or: args = parse_args("My task description")

# Read/write files
content = safe_read("input.txt")
ok = safe_write("output.txt", new_content)

# Compute hash
h = file_hash("large_file.bin")

# Validate input
is_valid = validate_email("user@example.com")
```

#### From Command Line

```bash
# Parse args (script can be called directly)
python3 -c "from dispection.scripts.python.parse_args import parse_args; args = parse_args(); print(args.input)"

# Or make scripts executable
chmod +x /home/vsad/Dev/Dispection/dispection/scripts/python/parse_args.py
# Then: python3 /home/vsad/Dev/Dispection/dispection/scripts/python/parse_args.py --input data.txt
```

### Token Optimization

These scripts save **40-70 tokens per task** by being reused instead of rewritten.

- **Before**: Agent writes argparse boilerplate, file I/O, validation from scratch each time
- **After**: Import/invoke these modules; fix once, benefit everywhere

### Adding New Scripts

1. Create the module in the appropriate subdirectory:
   - `scripts/python/` — Python modules
   - `scripts/shell/` — Shell utilities
   - `scripts/` — Any language or format

2. Follow the patterns:
   - Docstring at top describing purpose
   - Functions with clear, single responsibilities
   - No hardcoded paths; use parameters or `~`/`$HOME`
   - Error handling appropriate to the task

3. Optional: Update `scripts/README.md` with the new module

### License

MIT. See the main `LICENSE` file at the skill root.
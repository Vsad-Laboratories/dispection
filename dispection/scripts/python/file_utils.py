#!/usr/bin/env python3
"""Reusable file operations for Dispection agents.

Use these functions instead of writing file I/O boilerplate every time.
"""

import os
import hashlib
import tempfile
from pathlib import Path
from typing import Optional, Union


def safe_read(
    path: Union[str, Path],
    encoding: str = "utf-8",
    errors: str = "strict",
) -> Optional[str]:
    """Read file with error handling.

    Returns None if the file does not exist (no exception raised).

    Args:
        path: File path (string or Path object).
        encoding: Text encoding.
        errors: How to handle encoding errors.

    Returns:
        File contents as string, or None if file not found.
    """
    path = Path(path)
    if not path.exists():
        return None
    try:
        return path.read_text(encoding=encoding, errors=errors)
    except Exception:
        return None


def safe_write(
    path: Union[str, Path],
    content: str,
    *,
    encoding: str = "utf-8",
    create_backup: bool = True,
    backup_suffix: str = ".bak",
) -> bool:
    """Write file with backup and error handling.

    If the file exists and ``create_backup`` is True, a backup is created
    before writing. On failure, the backup is restored.

    Args:
        path: File path (string or Path object).
        content: Content to write.
        encoding: Text encoding.
        create_backup: Whether to create a backup of the existing file.
        backup_suffix: Suffix for the backup file.

    Returns:
        True if writing succeeded, False if it failed (backup restored).
    """
    path = Path(path)
    try:
        if create_backup and path.exists():
            backup_path = path.with_suffix(backup_suffix)
            # Avoid infinite recursion: don't back up an existing bak
            if not Path(backup_path).exists():
                path.rename(backup_path)
            else:
                # Remove the stale backup and make a new one
                backup_path.unlink()
                path.rename(backup.parent / (backup.stem + "_" + str(__import__("time").time()) + backup_suffix))

        path.write_text(content, encoding=encoding)
        # Remove backup on success if it was just created
        if create_backup:
            backup = path.with_suffix(backup_suffix)
            if backup.exists() and backup.resolve() != path.resolve():
                backup.unlink()

        return True
    except Exception:
        # Attempt to restore backup on failure
        if create_backup:
            backup_path = path.with_suffix(backup_suffix)
            if backup_path.exists():
                try:
                    backup_path.rename(path)
                except Exception:
                    pass
        return False


def file_hash(
    path: Union[str, Path],
    algorithm: str = "sha256",
    chunk_size: int = 8192,
) -> str:
    """Compute the hash of a file.

    Reads the file in chunks to avoid loading large files entirely into memory.

    Args:
        path: File path (string or Path object).
        algorithm: Hash algorithm name (e.g. "sha256", "md5").
        chunk_size: Number of bytes to read at a time.

    Returns:
        Hex digest of the hash.
    """
    h = hashlib.new(algorithm)
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(chunk_size), b""):
            h.update(chunk)
    return h.hexdigest()


def ensure_dir(
    path: Union[str, Path],
    *,
    mode: int = 0o755,
) -> Path:
    """Ensure a directory exists, creating it if necessary.

    Args:
        path: Directory path (string or Path object).
        mode: Permission mode for new directory.

    Returns:
        The Path object for the ensured directory.
    """
    path = Path(path)
    path.mkdir(parents=True, exist_ok=True, mode=mode)
    return path


def backup_file(
    path: Union[str, Path],
    *,
    destination: Optional[Union[str, Path]] = None,
    suffix: str = ".bak",
) -> Optional[Path]:
    """Create a backup of a file.

    Args:
        path: Source file path.
        destination: Destination path for the backup. If None, creates
            ``<path><suffix>`` in the same directory.
        suffix: Suffix to append to the filename if no destination given.

    Returns:
        Path to the backup file, or None if the source does not exist.
    """
    source = Path(path)
    if not source.exists():
        return None

    if destination is not None:
        dest = Path(destination)
    else:
        dest = source.parent / (source.name + suffix)

    try:
        dest.write_text(source.read_text(), encoding="utf-8")
        return dest
    except Exception:
        return None
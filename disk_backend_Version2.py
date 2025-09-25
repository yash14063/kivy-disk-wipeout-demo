import random
import time

class DiskBackend:
    """Advanced simulated backend for disk operations."""

    def __init__(self):
        self.disks = [
            {'path': '/dev/nvme0n1', 'size': '931GB', 'type': 'NVME', 'model': 'CT1000P3SSD8', 'status': 'PROTECTED'},
            {'path': '/dev/sda', 'size': '931GB', 'type': 'HDD', 'model': 'TOSHIBA MQ04ABF1', 'status': 'PROTECTED'},
            {'path': '/dev/nvme0n2', 'size': '512GB', 'type': 'NVME', 'model': 'CT500P2SSD8', 'status': 'UNPROTECTED'},
        ]
        self.log_entries = []
        self.last_error = None

    def list_disks(self):
        """Return the current disk list."""
        self._log('Listed disks.')
        return self.disks

    def get_disk_info(self, path):
        """Return info for a specific disk."""
        disk = next((d for d in self.disks if d['path'] == path), None)
        self._log(f"Fetched info for disk {path}.")
        return disk

    def add_disk(self, path, size, dtype, model, status):
        """Add a disk (for demo/testing only)."""
        self.disks.append({
            'path': path,
            'size': size,
            'type': dtype,
            'model': model,
            'status': status
        })
        self._log(f"Added disk {path}.")

    def remove_disk(self, path):
        """Remove a disk (for demo/testing only)."""
        self.disks = [d for d in self.disks if d['path'] != path]
        self._log(f"Removed disk {path}.")

    def protect_disk(self, path):
        """Set disk status to PROTECTED."""
        disk = self.get_disk_info(path)
        if disk:
            disk['status'] = 'PROTECTED'
            self._log(f"Protected disk {path}.")

    def unprotect_disk(self, path):
        """Set disk status to UNPROTECTED."""
        disk = self.get_disk_info(path)
        if disk:
            disk['status'] = 'UNPROTECTED'
            self._log(f"Unprotected disk {path}.")

    def wipe_disk(self, path, passes, verify, force):
        """
        Simulate wiping a disk.
        Returns dict with: success(bool), message(str), error(str|None)
        """
        disk = self.get_disk_info(path)
        if not disk:
            error = "Disk not found."
            self.last_error = error
            self._log(f"Wipe failed: {error}")
            return {'success': False, 'message': '', 'error': error}

        if disk['status'] == 'PROTECTED' and not force:
            error = "Disk is protected. Use force to wipe."
            self.last_error = error
            self._log(f"Wipe failed: {error}")
            return {'success': False, 'message': '', 'error': error}

        # Simulate time taken for wiping
        simulated_time = random.uniform(0.5, 2.0) * passes
        time.sleep(0.05)  # fast for demo, make longer for realism

        # Simulate possible error
        if random.random() < 0.1:  # 10% chance of random failure
            error = "Disk wipe failed due to simulated hardware error."
            self.last_error = error
            self._log(f"Wipe failed: {error}")
            return {'success': False, 'message': '', 'error': error}

        # Success
        disk['status'] = 'UNPROTECTED'
        msg = f"Wiped {path} with {passes} passes. Verify: {verify}, Force: {force}"
        self._log(msg)
        return {'success': True, 'message': msg, 'error': None}

    def get_log(self):
        """Return log entries as a string."""
        return '\n'.join(self.log_entries)

    def clear_log(self):
        self.log_entries = []
        self._log("Log cleared.")

    def _log(self, entry):
        timestamp = time.strftime("[%H:%M:%S]", time.localtime())
        self.log_entries.append(f"{timestamp} {entry}")
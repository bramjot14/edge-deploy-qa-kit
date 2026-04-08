from __future__ import annotations

from edge_deploy_qa.models import Device, ReleaseManifest


def verify_device(device: Device, release: ReleaseManifest) -> dict:
    reasons = []

    if device.blocked:
        reasons.append("Device is blocked for maintenance or policy reasons.")
    if device.device_type not in release.target_device_types:
        reasons.append(f"Unsupported device type: {device.device_type}.")
    if device.model not in release.supported_models:
        reasons.append(f"Unsupported model: {device.model}.")
    if device.os_name.lower() not in {value.lower() for value in release.supported_os}:
        reasons.append(f"Unsupported OS: {device.os_name}.")
    if device.ram_gb < release.minimum_ram_gb:
        reasons.append(f"Insufficient RAM: {device.ram_gb} GB.")
    if device.disk_gb < release.minimum_disk_gb:
        reasons.append(f"Insufficient disk: {device.disk_gb} GB.")
    missing_ports = [port for port in release.required_ports if port not in device.open_ports]
    if missing_ports:
        reasons.append(f"Missing required ports: {missing_ports}.")
    if device.status.lower() != "idle":
        reasons.append(f"Device state must be idle before upgrade. Observed: {device.status}.")
    if not release.checksum.startswith("sha256:"):
        reasons.append("Release checksum is not in the expected sha256 format.")

    return {
        "hostname": device.hostname,
        "passed": len(reasons) == 0,
        "reasons": reasons or ["Ready for upgrade."],
        "target_version": release.version,
        "site": device.site,
    }


def verify_inventory(devices: list[Device], release: ReleaseManifest) -> dict:
    results = [verify_device(device, release) for device in devices]
    passed = [item for item in results if item["passed"]]
    failed = [item for item in results if not item["passed"]]

    return {
        "release_version": release.version,
        "customer_standard": release.customer_standard,
        "total_devices": len(results),
        "passed_count": len(passed),
        "failed_count": len(failed),
        "results": results,
    }

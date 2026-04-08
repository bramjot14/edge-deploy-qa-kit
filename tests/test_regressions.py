import json
from pathlib import Path

from edge_deploy_qa.loader import load_release
from edge_deploy_qa.models import Device
from edge_deploy_qa.verifier import verify_device


def test_bug_201_windows_style_manifest_path_is_supported(tmp_path):
    release_data = {
        "version": "4.3.1",
        "supported_models": ["EVT-ENC-200"],
        "supported_os": ["ubuntu"],
        "minimum_ram_gb": 8,
        "minimum_disk_gb": 40,
        "required_ports": [22, 443],
        "target_device_types": ["encoder"],
        "checksum": "sha256:abc123",
        "customer_standard": "Test",
    }
    release_file = tmp_path / "release_windows.json"
    release_file.write_text(json.dumps(release_data), encoding="utf-8")

    windows_style_path = str(release_file).replace("/", "\\")
    release = load_release(windows_style_path)

    assert release.version == "4.3.1"


def test_bug_202_busy_device_is_rejected_for_upgrade():
    release = load_release("releases/release_2026_04.json")
    device = Device(
        hostname="mv-busy-01",
        device_type="multiviewer",
        model="EVT-MV-10",
        os_name="windows",
        ram_gb=16,
        disk_gb=120,
        open_ports=[22, 443],
        status="active",
        current_version="4.2.0",
        site="Burlington QA",
        blocked=False,
    )

    result = verify_device(device, release)
    assert result["passed"] is False
    assert any("idle" in reason for reason in result["reasons"])

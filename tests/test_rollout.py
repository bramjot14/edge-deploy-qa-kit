from edge_deploy_qa.loader import load_inventory, load_release
from edge_deploy_qa.rollout import simulate_rollout
from edge_deploy_qa.verifier import verify_inventory


def test_rollout_only_upgrades_eligible_devices():
    devices = load_inventory("inventory/devices.json")
    release = load_release("releases/release_2026_04.json")
    verification_report = verify_inventory(devices, release)

    rollout_report = simulate_rollout(verification_report)

    assert rollout_report["summary"]["upgraded_count"] == 1
    assert rollout_report["summary"]["skipped_count"] == 3
    assert rollout_report["upgraded"][0]["hostname"] == "enc-qa-01"

from edge_deploy_qa.loader import load_inventory, load_release
from edge_deploy_qa.verifier import verify_inventory


def test_verify_inventory_contains_pass_and_fail():
    devices = load_inventory("inventory/devices.json")
    release = load_release("releases/release_2026_04.json")

    report = verify_inventory(devices, release)

    assert report["total_devices"] == 4
    assert report["passed_count"] == 1
    assert report["failed_count"] == 3
    enc_result = next(item for item in report["results"] if item["hostname"] == "enc-qa-01")
    assert enc_result["passed"] is True

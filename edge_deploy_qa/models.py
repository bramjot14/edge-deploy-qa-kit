from dataclasses import dataclass
from typing import List


@dataclass
class Device:
    hostname: str
    device_type: str
    model: str
    os_name: str
    ram_gb: int
    disk_gb: int
    open_ports: List[int]
    status: str
    current_version: str
    site: str
    blocked: bool = False


@dataclass
class ReleaseManifest:
    version: str
    supported_models: List[str]
    supported_os: List[str]
    minimum_ram_gb: int
    minimum_disk_gb: int
    required_ports: List[int]
    target_device_types: List[str]
    checksum: str
    customer_standard: str

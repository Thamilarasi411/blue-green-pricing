# backend/app/version_router.py
import ipaddress
import random
from typing import Any, Dict, Optional, Tuple


from itsdangerous import URLSafeSerializer, BadSignature




class VersionRouter:
    """Encapsulate routing logic: cookie, header, ip, percentage.


Configuration is passed as a dictionary. The manager handles cookie signing
(via itsdangerous) to avoid cookie tampering.
"""

def __init__(self, config: Dict[str, Any]):
    self.config = config
    weights = config.get("percentage", {}).get("weights", {})
    self.versions = list(weights.keys()) if weights else ["blue", "green"]
    self.cookie_cfg = config.get("cookie", {})
    self.header_cfg = config.get("header", {})  
    self.ip_cfg = config.get("ip", {})  
    self.percentage_cfg = config.get("percentage", {})
    secret = config.get("secret_key")   
    self.serializer = URLSafeSerializer(secret) if secret else None

def _normalize_version(self, v: str) -> Optional[str]:
    if not v:
        return None
    v_lower = v.lower()
    for available in self.versions:
        if available.lower() == v_lower:
            return available
    return None




# cookie-based routing
def from_cookie(self, request) -> Optional[str]:
    if not self.cookie_cfg.get("enabled", True):
        return None
    cookie_name = self.cookie_cfg.get("name", "pricing_version")
    raw = request.cookies.get(cookie_name)
    if not raw: 
        return None
    if not self.serializer:
        return self._normalize_version(raw)
    try:
        val = self.serializer.loads(raw)
        return self._normalize_version(val)
    except BadSignature:
        return None
    
    
    
    
# header-based routing
def from_header(self, request) -> Optional[str]:
    if not self.header_cfg.get("enabled", True):
        return None
    header_name = self.header_cfg.get("name", "X-Version")
    val = request.headers.get(header_name)
    return self._normalize_version(val)




# IP-based routing
def from_ip(self, client_ip: str) -> Optional[str]:
    if not self.ip_cfg.get("enabled", True):
        return None
    rules = self.ip_cfg.get("rules", [])
    for rule in rules:
        try:
            net = ipaddress.ip_network(rule.get("cidr"))
            if ipaddress.ip_address(client_ip) in net:
                return self._normalize_version(rule.get("version"))
        except Exception:
            continue
    return None








# percentage-based routing
def from_percentage(self) -> str:
    weights = self.percentage_cfg.get("weights", {})
    total = sum(weights.values())
    if total <= 0:
    # fallback: round-robin/random selection
        return random.choice(self.versions)
    rnd = random.uniform(0, total)
    upto = 0.0
    for v, w in weights.items():
        upto += w
    if rnd <= upto:
        return v
    return self.versions[0]







# top-level selection following configured order
def select(self, request, client_ip: str) -> Tuple[str, str]:
    order = self.config.get("rules_order", ["cookie", "header", "ip", "percentage"])
    for rule in order:
        if rule == "cookie":
            v = self.from_cookie(request)
            if v:
                return v, "cookie"
        elif rule == "header":
            v = self.from_header(request)
            if v:
                return v, "header"
        elif rule == "ip":
            v = self.from_ip(client_ip)
        if v:
            return v, "ip"
        elif rule == "percentage":
            v = self.from_percentage()
        return v, "percentage"


# default fallback
    return self.from_percentage(), "percentage"




# produce signed cookie value
def make_signed_cookie(self, version: str) -> str:
    if not self.serializer:
        return version
    return self.serializer.dumps(version)
from fastmcp import FastMCP
from typing import Dict, Any, Optional
from client import ZGuardClient

mcp = FastMCP("Zscaler-AI-Guard-Control-Plane")
zg_client = ZGuardClient()

# ==========================================
# Detection Policies
# ==========================================

@mcp.tool()
async def list_policy_summaries() -> Dict[str, Any]:
    """Returns a lightweight list of all detection policies (IDs, names, versions, timestamps only)."""
    return await zg_client._request("GET", "/detections/policy-summaries")

@mcp.tool()
async def list_policies() -> Dict[str, Any]:
    """Returns all detection policies with full detector configuration."""
    return await zg_client._request("GET", "/detections/policies")

@mcp.tool()
async def get_policy(policy_id: int) -> Dict[str, Any]:
    """Fetch a specific detection policy by its numeric ID."""
    return await zg_client._request("GET", f"/detections/policies/{policy_id}")

@mcp.tool()
async def get_policy_by_name(policy_name: str) -> Dict[str, Any]:
    """Fetch a specific detection policy by its exact name."""
    import urllib.parse
    encoded_name = urllib.parse.quote(policy_name)
    return await zg_client._request("GET", f"/detections/policies/name/{encoded_name}")

@mcp.tool()
async def create_policy(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Creates a new detection policy. Provide the full JSON configuration payload."""
    return await zg_client._request("POST", "/detections/policies", json_data=payload)

@mcp.tool()
async def update_policy(policy_id: int, payload: Dict[str, Any]) -> Dict[str, Any]:
    """Replaces a detection policy completely. Provide the policy ID and the full JSON payload."""
    return await zg_client._request("PUT", f"/detections/policies/{policy_id}", json_data=payload)

@mcp.tool()
async def enable_policy_controls(policy_id: int, payload: Dict[str, Any]) -> Dict[str, Any]:
    """Partially updates the enabled/disabled state of individual policy controls. Provide the policy ID and the PATCH JSON payload."""
    return await zg_client._request("PATCH", f"/detections/policies/{policy_id}/controls", json_data=payload)

@mcp.tool()
async def delete_policy(policy_id: int, delete_references: bool = False) -> Dict[str, Any]:
    """Permanently deletes a detection policy. Set delete_references=True to cascade-delete all referencing match rules and LLM assignments."""
    path = f"/detections/policies/{policy_id}"
    if delete_references:
        path += "?deleteReferences=true"
    return await zg_client._request("DELETE", path)

@mcp.tool()
async def check_policy_references(policy_id: int) -> Dict[str, Any]:
    """Check if a policy is referenced by any active match rules or LLM applications."""
    return await zg_client._request("GET", f"/detections/policies/{policy_id}/referential-check")

# ==========================================
# Match Rules
# ==========================================

@mcp.tool()
async def list_match_rules() -> Dict[str, Any]:
    """Returns all match rules for the tenant."""
    return await zg_client._request("GET", "/detections/policy-match-rules")

@mcp.tool()
async def get_match_rule(rule_id: int) -> Dict[str, Any]:
    """Fetch a specific match rule by its numeric ID."""
    return await zg_client._request("GET", f"/detections/policy-match-rules/{rule_id}")

@mcp.tool()
async def get_match_rule_by_name(rule_name: str) -> Dict[str, Any]:
    """Fetch a specific match rule by its exact name."""
    import urllib.parse
    encoded_name = urllib.parse.quote(rule_name)
    return await zg_client._request("GET", f"/detections/policy-match-rules/name/{encoded_name}")

@mcp.tool()
async def create_match_rule(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Creates a new match rule. Provide the full JSON configuration payload."""
    return await zg_client._request("POST", "/detections/policy-match-rules", json_data=payload)

@mcp.tool()
async def update_match_rule(rule_id: int, payload: Dict[str, Any]) -> Dict[str, Any]:
    """Replaces a match rule completely. Provide the rule ID and the full JSON payload."""
    return await zg_client._request("PUT", f"/detections/policy-match-rules/{rule_id}", json_data=payload)

@mcp.tool()
async def delete_match_rule(rule_id: int) -> Dict[str, Any]:
    """Permanently deletes a match rule."""
    return await zg_client._request("DELETE", f"/detections/policy-match-rules/{rule_id}")

# ==========================================
# LLM Applications
# ==========================================

@mcp.tool()
async def list_llm_applications() -> Dict[str, Any]:
    """Returns all LLM applications for the tenant."""
    return await zg_client._request("GET", "/llm-applications")

@mcp.tool()
async def get_llm_application(app_id: int) -> Dict[str, Any]:
    """Fetch a specific LLM application by its numeric ID."""
    return await zg_client._request("GET", f"/llm-applications/{app_id}")

@mcp.tool()
async def get_llm_application_by_name(app_name: str) -> Dict[str, Any]:
    """Fetch a specific LLM application by its exact name."""
    import urllib.parse
    encoded_name = urllib.parse.quote(app_name)
    return await zg_client._request("GET", f"/llm-applications/name/{encoded_name}")

@mcp.tool()
async def create_llm_application(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Creates a new LLM application. Provide the full JSON configuration payload."""
    return await zg_client._request("POST", "/llm-applications", json_data=payload)

@mcp.tool()
async def update_llm_application(app_id: int, payload: Dict[str, Any]) -> Dict[str, Any]:
    """Replaces an LLM application completely. Provide the app ID and the full JSON payload."""
    return await zg_client._request("PUT", f"/llm-applications/{app_id}", json_data=payload)

@mcp.tool()
async def delete_llm_application(app_id: int) -> Dict[str, Any]:
    """Permanently deletes an LLM application."""
    return await zg_client._request("DELETE", f"/llm-applications/{app_id}")

@mcp.tool()
async def check_application_references(app_id: int) -> Dict[str, Any]:
    """Check if an LLM application is referenced by any active match rules."""
    return await zg_client._request("GET", f"/llm-applications/{app_id}/referential-check")

# ==========================================
# LLM Providers
# ==========================================

@mcp.tool()
async def list_llm_providers() -> Dict[str, Any]:
    """Returns all LLM providers for the tenant."""
    return await zg_client._request("GET", "/llm-providers")

@mcp.tool()
async def get_llm_provider(provider_id: int) -> Dict[str, Any]:
    """Fetch a specific LLM provider by its numeric ID."""
    return await zg_client._request("GET", f"/llm-providers/{provider_id}")

@mcp.tool()
async def get_llm_provider_by_name(provider_name: str) -> Dict[str, Any]:
    """Fetch a specific LLM provider by its exact name."""
    import urllib.parse
    encoded_name = urllib.parse.quote(provider_name)
    return await zg_client._request("GET", f"/llm-providers/name/{encoded_name}")

@mcp.tool()
async def create_llm_provider(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Creates a new LLM provider. Provide the full JSON configuration payload."""
    return await zg_client._request("POST", "/llm-providers", json_data=payload)

@mcp.tool()
async def update_llm_provider(provider_id: int, payload: Dict[str, Any]) -> Dict[str, Any]:
    """Replaces an LLM provider completely. Provide the provider ID and the full JSON payload."""
    return await zg_client._request("PUT", f"/llm-providers/{provider_id}", json_data=payload)

@mcp.tool()
async def delete_llm_provider(provider_id: int, delete_references: bool = False) -> Dict[str, Any]:
    """Permanently deletes an LLM provider. Set delete_references=True to cascade-delete referencing LLM applications."""
    path = f"/llm-providers/{provider_id}"
    if delete_references:
        path += "?deleteReferences=true"
    return await zg_client._request("DELETE", path)

@mcp.tool()
async def check_provider_references(provider_id: int) -> Dict[str, Any]:
    """Check if a provider is referenced by any LLM applications."""
    return await zg_client._request("GET", f"/llm-providers/{provider_id}/referential-check")

if __name__ == "__main__":
    mcp.run()

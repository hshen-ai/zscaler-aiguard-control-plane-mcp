import os
import urllib.request
import urllib.parse
import json
import ssl
from typing import Dict, Any, Optional
import httpx

class ZGuardClient:
    def __init__(self):
        self.client_id = os.environ.get('ZSCALER_CLIENT_ID')
        self.client_secret = os.environ.get('ZSCALER_CLIENT_SECRET')
        self.vanity_domain = os.environ.get('ZSCALER_VANITY_DOMAIN')
        
        if not all([self.client_id, self.client_secret, self.vanity_domain]):
            raise ValueError("Missing required Zscaler environment variables: ZSCALER_CLIENT_ID, ZSCALER_CLIENT_SECRET, ZSCALER_VANITY_DOMAIN")
            
        self.oauth_url = f"https://{self.vanity_domain}.zslogin.net/oauth2/v1/token"
        self.base_url = "https://api.zsapi.net/aiguard/v1"
        self.token: Optional[str] = None

    def _get_token(self) -> str:
        payload = {
            'grant_type': 'client_credentials',
            'client_id': self.client_id,
            'client_secret': self.client_secret,
            'audience': 'https://api.zscaler.com'
        }
        data = urllib.parse.urlencode(payload).encode()
        req = urllib.request.Request(self.oauth_url, data=data, headers={'Content-Type': 'application/x-www-form-urlencoded'})
        
        try:
            res = urllib.request.urlopen(req, context=ssl._create_unverified_context())
            token_data = json.loads(res.read())
            self.token = token_data['access_token']
            return self.token
        except Exception as e:
            raise RuntimeError(f"ZIdentity Auth Failed: {e}")

    async def _request(self, method: str, path: str, json_data: Optional[Dict[str, Any]] = None) -> Any:
        if not self.token:
            self._get_token()
            
        url = f"{self.base_url}{path}"
        headers = {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json"
        }
        
        async with httpx.AsyncClient(verify=False) as client:
            try:
                response = await client.request(method, url, headers=headers, json=json_data)
                
                # If unauthorized, refresh token and retry once
                if response.status_code == 401:
                    self._get_token()
                    headers["Authorization"] = f"Bearer {self.token}"
                    response = await client.request(method, url, headers=headers, json=json_data)
                    
                response.raise_for_status()
                
                # DELETE often returns 204 No Content
                if response.status_code == 204:
                    return {"status": "success", "message": "Resource deleted successfully"}
                    
                return response.json()
            except httpx.HTTPStatusError as e:
                try:
                    error_data = e.response.json()
                    raise RuntimeError(f"API Error {e.response.status_code}: {error_data.get('errorMessage', error_data)}")
                except:
                    raise RuntimeError(f"HTTP Error {e.response.status_code}: {e.response.text}")
            except Exception as e:
                raise RuntimeError(f"Request failed: {e}")
